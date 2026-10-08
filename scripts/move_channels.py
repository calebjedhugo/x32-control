#!/usr/bin/env python3
"""
Move whole channel strips (name, input source, preamp, gate, comp, EQ, insert,
mix + all bus sends, DCA/mute groups, automix) plus stereo links and any
output (P16/aux/main) tapping a moved channel's direct out to new channel numbers.

Uses the X32's own node format: reads each strip with /node, rewrites the
channel number, writes it back with "/". Every run backs up the original
strips first; --restore puts a backup back exactly.

Usage:
    python move_channels.py --recon 8-16
    python move_channels.py --map 15:8,16:9,8:10,9:11,10:12,11:13,12:14,13:15,14:16
    python move_channels.py --restore captures/chmove_backup_<ts>.json
"""

import argparse
import json
import socket
import sys
import time
from datetime import datetime
from pathlib import Path

from pythonosc.osc_message import OscMessage
from pythonosc.osc_message_builder import OscMessageBuilder

sys.path.insert(0, str(Path(__file__).parent))
from common import load_config  # noqa: E402

SUBNODES = (["config", "delay", "preamp", "gate", "gate/filter", "dyn", "dyn/filter",
             "insert", "eq", "eq/1", "eq/2", "eq/3", "eq/4", "grp", "automix"]
            + [f"mix/{b:02d}" for b in range(1, 17)] + ["mix"])  # mix last: restores mute/fader
OUTPUT_SRCS = ([f"/outputs/main/{i:02d}/src" for i in range(1, 17)]
               + [f"/outputs/aux/{i:02d}/src" for i in range(1, 7)]
               + [f"/outputs/p16/{i:02d}/src" for i in range(1, 17)]
               + [f"/outputs/aes/{i:02d}/src" for i in range(1, 3)]
               + [f"/outputs/rec/{i:02d}/src" for i in range(1, 3)])
# X32 output source index: 0 off, 1-3 main, 4-19 bus, 20-25 mtx, 26-57 ch direct out 1-32
DIRECT_OUT_BASE = 26


class X32:
    def __init__(self):
        cfg = load_config()
        self.addr = (cfg["mixer_ip"], cfg["mixer_port"])
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.settimeout(0.5)

    def _send(self, address, *args):
        b = OscMessageBuilder(address=address)
        for a in args:
            b.add_arg(a)
        self.sock.sendto(b.build().dgram, self.addr)

    def _recv(self, want):
        end = time.time() + 0.6
        while time.time() < end:
            try:
                data, _ = self.sock.recvfrom(65536)
            except socket.timeout:
                return None
            m = OscMessage(data)
            if want(m):
                return m
        return None

    def query(self, address, tries=4):
        for _ in range(tries):
            self._send(address)
            m = self._recv(lambda m: m.address == address)
            if m is not None:
                return m.params[0] if m.params else None
        return None

    def node(self, path, tries=4):
        """Return the node text line for e.g. 'ch/08/config'."""
        for _ in range(tries):
            self._send("/node", path)
            m = self._recv(lambda m: m.address == "node" and m.params
                           and m.params[0].lstrip("/").startswith(path + " "))
            if m is not None:
                return m.params[0].rstrip("\n")
        return None

    def set_node(self, line):
        self._send("/", line)
        time.sleep(0.01)

    def set(self, address, value):
        self._send(address, value)
        time.sleep(0.01)


def read_strip(x, ch):
    out = {}
    for sub in SUBNODES:
        line = x.node(f"ch/{ch:02d}/{sub}")
        if line is None:
            raise RuntimeError(f"no reply for ch/{ch:02d}/{sub} — aborting before any write")
        out[sub] = line
    return out


def retarget(line, src, dst):
    prefix_old = f"/ch/{src:02d}/"
    body = line if line.startswith("/") else "/" + line
    assert body.startswith(prefix_old), body
    return f"/ch/{dst:02d}/" + body[len(prefix_old):]


def link_pairs():
    return [(i, i + 1) for i in range(1, 32, 2)]


def recon(x, chans):
    data = {"timestamp": datetime.now().isoformat(), "strips": {}, "links": {},
            "keysrc": {}, "outputs": {}}
    for ch in chans:
        data["strips"][ch] = read_strip(x, ch)
    for a, b in link_pairs():
        data["links"][f"{a}-{b}"] = x.query(f"/config/chlink/{a}-{b}")
    for ch in range(1, 33):
        data["keysrc"][ch] = {"gate": x.query(f"/ch/{ch:02d}/gate/keysrc"),
                              "dyn": x.query(f"/ch/{ch:02d}/dyn/keysrc")}
    for a in OUTPUT_SRCS:
        data["outputs"][a] = x.query(a)
    return data


def save_backup(data):
    path = Path(__file__).parent.parent / "captures" / f"chmove_backup_{datetime.now():%Y-%m-%d_%H%M%S}.json"
    path.write_text(json.dumps(data, indent=1))
    return path


def report_refs(data, chans):
    issues = []
    for ch, k in data["keysrc"].items():
        for kind, v in k.items():
            if v is None:
                issues.append(f"ch{ch} {kind} key source unreadable")
            elif v and int(v) in chans:  # 0 = self; 1-32 = channel N (verify on desk)
                issues.append(f"ch{ch} {kind} key source -> ch{v}")
    for a, v in data["outputs"].items():
        if v is None:
            issues.append(f"{a} unreadable")
        elif DIRECT_OUT_BASE <= int(v) < DIRECT_OUT_BASE + 32 and int(v) - DIRECT_OUT_BASE + 1 in chans:
            issues.append(f"{a} = direct out ch{int(v) - DIRECT_OUT_BASE + 1}")
    return issues


def apply_map(x, mapping, verify_only=False):
    srcs = sorted(mapping)
    chans = sorted(set(srcs) | set(mapping.values()))
    data = recon(x, chans)
    backup = save_backup(data)
    print(f"backup: {backup}")
    refs = [r for r in report_refs(data, chans) if "direct out" not in r]
    if refs:
        print("REFERENCES OUTSIDE THE STRIPS (not moved):\n  " + "\n  ".join(refs))
        print("aborting — resolve these first")
        return 2
    # outputs tapping a moved channel's direct out follow it to its new number
    new_outputs = {}
    for a, v in data["outputs"].items():
        ch = int(v) - DIRECT_OUT_BASE + 1
        if DIRECT_OUT_BASE <= int(v) < DIRECT_OUT_BASE + 32 and ch in mapping:
            new_outputs[a] = DIRECT_OUT_BASE + mapping[ch] - 1

    # new link state per pair: keep only if both members came from one old linked pair
    new_links = {}
    inv = {d: s for s, d in mapping.items()}
    for a, b in link_pairs():
        if a not in inv and b not in inv:
            continue
        sa, sb = inv.get(a, a), inv.get(b, b)
        new_links[f"{a}-{b}"] = int(sb == sa + 1 and sa % 2 == 1 and bool(data["links"].get(f"{sa}-{sb}")))

    for ch in chans:  # silence moving strips during the copy
        x.set(f"/ch/{ch:02d}/mix/on", 0)
    for pair, v in new_links.items():
        x.set(f"/config/chlink/{pair}", v)
    for s, d in mapping.items():
        for sub in SUBNODES:  # mix node last -> restores real mute/fader/pan
            x.set_node(retarget(data["strips"][s][sub], s, d))
    for a, v in new_outputs.items():
        x.set(a, v)

    time.sleep(0.3)
    bad = []
    for s, d in mapping.items():
        for sub in SUBNODES:
            want = retarget(data["strips"][s][sub], s, d)
            got = x.node(f"ch/{d:02d}/{sub}")
            got = got if got is None or got.startswith("/") else "/" + got
            if got != want:
                bad.append((d, sub, want, got))
    for pair, v in new_links.items():
        if x.query(f"/config/chlink/{pair}") != v:
            bad.append(("link", pair, v, x.query(f"/config/chlink/{pair}")))
    for a, v in new_outputs.items():
        if x.query(a) != v:
            bad.append(("output", a, v, x.query(a)))
    if bad:
        print(f"VERIFY FAILED on {len(bad)} nodes:")
        for b in bad[:30]:
            print("  ", b)
        print(f"restore with: --restore {backup}")
        return 3
    print(f"moved {len(mapping)} strips, all {len(mapping) * len(SUBNODES)} nodes verified; links {new_links}; outputs {new_outputs}")
    return 0


def restore(x, path):
    data = json.loads(Path(path).read_text())
    for ch in data["strips"]:
        x.set(f"/ch/{int(ch):02d}/mix/on", 0)
    for pair, v in data["links"].items():
        if v is not None:
            x.set(f"/config/chlink/{pair}", v)
    for ch, strip in data["strips"].items():
        for sub in SUBNODES:
            x.set_node(strip[sub] if strip[sub].startswith("/") else "/" + strip[sub])
    for a, v in data["outputs"].items():
        if v is not None:
            x.set(a, v)
    print(f"restored {len(data['strips'])} strips from {path}")
    return 0


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--recon", help="range like 8-16: back up + report outside references, no writes")
    p.add_argument("--map", help="src:dst pairs, comma separated")
    p.add_argument("--restore", help="backup JSON to put back")
    a = p.parse_args()
    x = X32()
    if a.recon:
        lo, hi = map(int, a.recon.split("-"))
        chans = list(range(lo, hi + 1))
        data = recon(x, chans)
        print(f"backup: {save_backup(data)}")
        for ch in chans:
            print(ch, data["strips"][ch]["config"], "|", data["strips"][ch]["mix"], "|", data["strips"][ch]["grp"])
        print("links:", {k: v for k, v in data["links"].items()})
        refs = report_refs(data, chans)
        print("outside references:", refs or "none")
        return 0
    if a.map:
        mapping = {int(s): int(d) for s, d in (p.split(":") for p in a.map.split(","))}
        if sorted(mapping) != sorted(mapping.values()):
            sys.exit("map must be a permutation (every source also a destination)")
        return apply_map(x, mapping)
    if a.restore:
        return restore(x, a.restore)
    p.print_help()


if __name__ == "__main__":
    sys.exit(main())
