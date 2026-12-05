#!/usr/bin/env python3
"""Writes params.json and layout.conf for Cadenza (run by hand after a change; both files are committed).
The parameter ORDER is the VST index: append new parameters at the end, never reorder (saved projects
and Q-Link maps store values by index)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
LANES = ["Groove", "Rolling", "Sub", "Arp", "Melody", "Pad", "Lead"]
ROOTS = ["C", "C#", "D", "Eb", "E", "F", "F#", "G", "Ab", "A", "Bb", "B"]
SCALES = ["MINOR", "MAJOR", "DORIAN", "PHRYGIAN", "MIXOLYD", "LYDIAN", "HARM MIN", "GOA PHRYG"]

params = [
    {"key": "key", "name": "Key", "options": ROOTS, "default": "A"},
    {"key": "scale", "name": "Scale", "options": SCALES, "default": "MINOR"},
    {"key": "style", "name": "Style", "options": ["GROOVE", "ROLLING", "SUB"], "default": "GROOVE"},
    {"key": "seed", "name": "Seed", "min": 0, "max": 9999, "default": 1, "display": "int"},
    {"key": "prog", "name": "Progression", "options": ["SEED"] + [str(i) for i in range(1, 13)], "default": "SEED"},
    {"key": "generate", "name": "Generate", "momentary": True},
    {"key": "variate", "name": "Variate", "momentary": True},
    {"key": "form", "name": "Form", "options": ["16 BARS", "INTRO", "BUILD", "PEAK", "RELEASE"], "default": "16 BARS"},
    {"key": "bass_feel", "name": "Bass Feel", "options": ["MELODIC", "HYPNOTIC", "DRIVING", "MINIMAL"], "default": "MELODIC"},
    {"key": "tempo_ref", "name": "Tempo Ref", "min": 99, "max": 160, "default": 99, "display": "string"},
    {"key": "swing", "name": "Swing", "min": 50, "max": 75, "default": 50, "unit": "%", "display": "int"},
    {"key": "gate", "name": "Gate", "min": 25, "max": 200, "default": 100, "unit": "%", "display": "int"},
    {"key": "pad_mode", "name": "Pad", "options": ["SINGLE", "CHORD"], "default": "CHORD"},
    {"key": "cc_out", "name": "CC Out", "options": ["OFF", "SWEEP", "PORTA", "BOTH"], "default": "OFF"},
    {"key": "preset", "name": "Preset", "min": 1, "max": 32, "default": 1, "display": "int"},
    {"key": "preset_load", "name": "Load", "momentary": True},
    {"key": "preset_save", "name": "Save", "momentary": True},
    {"key": "cc_ch", "name": "Control Ch", "options": ["OFF"] + [str(c) for c in range(1, 17)], "default": "16"},
    {"key": "status", "name": "Status", "min": 0, "max": 1, "display": "string", "type": "readout"},
    {"key": "chords", "name": "Chords", "min": 0, "max": 1, "display": "string", "type": "readout"},
]
for l in range(7):
    n = l + 1
    params += [
        {"key": "l%d_on" % n, "name": "On", "options": ["OFF", "ON"], "default": "ON"},
        {"key": "l%d_ch" % n, "name": "Channel", "min": 1, "max": 16, "default": n, "display": "int"},
        {"key": "l%d_oct" % n, "name": "Octave", "min": -2, "max": 2, "default": 0, "display": "string"},
        {"key": "l%d_var" % n, "name": "Variation", "min": 0, "max": 99, "default": 0, "display": "string"},
        {"key": "l%d_dice" % n, "name": "Dice", "momentary": True},
        {"key": "l%d_pat" % n, "name": "Steps", "min": 0, "max": 1, "display": "string", "type": "readout"},
    ]
# TO CLIP (1.1.0), appended last: the lanes into the clip(s) selected on the Force (mpc-clip-bridge)
params += [
    {"key": "to_clip", "name": "To Clip", "momentary": True},
    {"key": "clip_bars", "name": "Clip Len", "options": ["FORM", "1 BAR", "2 BARS", "4 BARS", "8 BARS", "16 BARS"], "default": "FORM"},
    {"key": "clip_part", "name": "Clip Part", "options": ["ALLE"] + ["%d %s" % (i + 1, LANES[i].upper()) for i in range(7)], "default": "ALLE"},
    {"key": "clip_status", "name": "Clip", "min": 0, "max": 1, "display": "string", "type": "readout"},
]
json.dump({"name": "Cadenza", "params": params}, open(os.path.join(HERE, "params.json"), "w"), indent=1)

# ---- skin layout, Force-Look (1.1.0, after mpc-vst-rattler 1.1): Goa magenta on plum ----
# force_look.py (vst.json "skin_post") repaints the generator's images and draws the #@title / #@frame / #@text lines.
LOOK = ("bg_top=1a0514 bg_bottom=4a0f3c glow=e05ad0 ray1=f06ee0 ray2=8a2a7a ray_alpha=34 panel=0e020a panel_alpha=175 "
        "frame=f06ee0 frame_text=1a0a18 title=ffffff sub=f7b2ee text=fff0fb knob_face=3a0e30 knob_rim=8a3a7a "
        "knob_track=5a1a4c knob_arc=f06ee0 pointer=ffffff slider_track=5a1a4c slider_fill=f06ee0 slider_cap=ffffff "
        "slider_cap_line=3a0e30 btn=b0309e btn_ring=f7b2ee btn_text=ffffff btn_down=f7b2ee btn_down_text=1a0a18 "
        "seg=3a0e30 seg_ring=8a3a7a seg_text=fff0fb seg_on=f06ee0 seg_on_ring=ffffff seg_on_text=1a0a18 "
        "pill_off=3a0e30 pill_on=f06ee0 pill_dot=ffffff list=0e020a list_ring=f06ee0 opt=2a0a22 opt_text=fff0fb "
        "opt_on=f06ee0 opt_on_text=1a0a18")
SUB = 'sub="CADENZA 1.1"'
KX = [118, 326, 534, 742, 950, 1158]
out = ["""# Cadenza MPC skin layout, Force-Look (1.1.0). Tabs: MAIN (key, scale, style, seed, progression, form,
# GENERATE / VARIATE / TO CLIP, the current bar of all 7 lanes and the chords), LANES 1-4 / LANES 5-7 (on, channel,
# octave, variation, dice, steps per lane), FEEL (bass feel, tempo ref, swing, gate, pad, CC out), PRESETS (presets,
# control ch, TO CLIP with CLIP LEN / CLIP PART). Q-Links carry knobs and selectors only. Generated by gen_layout.py.
style=plain
font_label=fonts/DejaVuSans-Bold.ttf
label_scale=1.35
scale_names=1
theme_bg=34102c
theme_ink=ffffff
theme_ink_dim=f29be8
theme_accent=f06ee0
theme_lcd=0e020a
theme_panel=34102c
theme_box=34102c
theme_accent_hi=ffffff
theme_ink_faint=34102c""", "#@look " + LOOK, ""]


def band(*buttons):
    for cx, lab, key in buttons:
        out.append('button cx=%d cy=118 w=200 h=60 label="%s" key=%s' % (cx, lab, key))


out += ["[tab MAIN]", '#@title text="MAIN" ' + SUB]
band((620, "GENERATE", "generate"), (835, "VARIATE", "variate"), (1150, "TO CLIP", "to_clip"))
out.append('#@frame x=20 y=156 w=1240 h=262 title="HARMONIE"')
for x, (lab, key) in zip(KX, [("KEY", "key"), ("SCALE", "scale"), ("STYLE", "style"), ("SEED", "seed"),
                               ("PROG", "prog"), ("FORM", "form")]):
    out.append('knob cx=%d cy=244 r=44 label="%s" key=%s' % (x, lab, key))
out.append('#@frame x=20 y=430 w=1240 h=276 title="AKTUELLER TAKT"')
rows = [478, 534, 590, 646]
for l in range(7):   # two columns: lanes 1-4 left, 5-7 right, the chords under them
    x0 = 40 if l < 4 else 660
    cy = rows[l % 4]
    out.append('#@text cx=%d cy=%d label="%d %s" size=20 align=left color=sub' % (x0, cy, l + 1, LANES[l].upper()))
    out.append('readout cx=%d cy=%d w=430 h=44 label="" key=l%d_pat tsize=24 tcolor=fff0fb' % (x0 + 375, cy, l + 1))
out.append('#@text cx=660 cy=646 label="CHORDS" size=20 align=left color=sub')
out.append('readout cx=1035 cy=646 w=430 h=44 label="" key=chords tsize=24 tcolor=f7b2ee')
out.append('qlinks "MAIN" = key,scale,style,seed,prog,form,swing,gate')

for t, lanes in (("LANES 1-4", range(0, 4)), ("LANES 5-7", range(4, 7))):
    out += ["", "[tab %s]" % t, '#@title text="%s" %s' % (t, SUB),
            '#@frame x=20 y=156 w=1240 h=550 title=""']
    for cx, lab in ((140, "SPUR"), (350, "CHANNEL"), (540, "OCTAVE"), (730, "VARIATION"), (900, "DICE"), (1110, "STEPS")):
        out.append('#@text cx=%d cy=188 label="%s" size=20 color=sub' % (cx, lab))
    for k, l in enumerate(lanes):
        n = l + 1
        cy = 252 + k * 128
        out += ['#@text cx=140 cy=%d label="%d %s" size=22' % (cy - 30, n, LANES[l].upper()),
                'enum_h cx=140 cy=%d label="" key=l%d_on sw=86 sh=48' % (cy + 14, n),
                'knob cx=350 cy=%d r=28 label="" key=l%d_ch lay=side bw=170 bh=64 vs=28' % (cy, n),
                'knob cx=540 cy=%d r=28 label="" key=l%d_oct lay=side bw=170 bh=64 vs=28' % (cy, n),
                'knob cx=730 cy=%d r=28 label="" key=l%d_var lay=side bw=170 bh=64 vs=28' % (cy, n),
                'button cx=900 cy=%d w=130 h=60 label="DICE" key=l%d_dice' % (cy, n),
                'readout cx=1110 cy=%d w=270 h=48 label="" key=l%d_pat tsize=20 tcolor=fff0fb' % (cy, n)]
    out.append('qlinks "%s" = %s' % (t.replace("LANES", "LN"), ",".join(
        "l%d_oct,l%d_var" % ((l + 1,) * 2) for l in lanes)))

out += ["", "[tab FEEL]", '#@title text="FEEL" ' + SUB, '#@frame x=20 y=156 w=1240 h=262 title="GEFUEHL"']
for x, (lab, key) in zip(KX, [("BASS FEEL", "bass_feel"), ("TEMPO REF", "tempo_ref"), ("SWING", "swing"),
                               ("GATE", "gate"), ("PAD", "pad_mode"), ("CC OUT", "cc_out")]):
    out.append('knob cx=%d cy=244 r=44 label="%s" key=%s' % (x, lab, key))
out += ['#@frame x=20 y=430 w=1240 h=276 title="STATUS"',
        'readout cx=640 cy=540 w=1180 h=56 label="" key=status tsize=28 tcolor=fff0fb',
        'qlinks "FEEL" = bass_feel,tempo_ref,swing,gate,pad_mode,cc_out']

out += ["", "[tab PRESETS]", '#@title text="PRESETS" ' + SUB,
        '#@frame x=20 y=156 w=600 h=262 title="SPEICHERPLATZ"',
        'button cx=120 cy=262 w=170 h=80 label="LOAD" key=preset_load',
        'knob cx=320 cy=248 r=46 label="PRESET" key=preset',
        'button cx=520 cy=262 w=170 h=80 label="SAVE" key=preset_save',
        '#@frame x=640 y=156 w=620 h=262 title="MIDI"',
        'knob cx=800 cy=248 r=46 label="CONTROL CH" key=cc_ch',
        '#@text cx=1060 cy=232 label="CC 100-116: GLOBAL" size=20 color=sub',
        '#@text cx=1060 cy=268 label="CC 117 / 118: TO CLIP / LEN" size=20 color=sub',
        '#@frame x=20 y=430 w=1240 h=276 title="CLIP"',
        'button cx=160 cy=512 w=200 h=60 label="TO CLIP" key=to_clip',
        'popup cx=420 cy=512 w=220 h=64 label="" key=clip_bars',
        '#@text cx=420 cy=560 label="CLIP LEN" size=20 color=sub',
        'popup cx=680 cy=512 w=240 h=64 label="" key=clip_part',
        '#@text cx=680 cy=560 label="CLIP PART" size=20 color=sub',
        '#@text cx=1010 cy=512 label="ALLE: Spur 1-7 ab der gewaehlten Spur" size=18 color=sub',
        'readout cx=640 cy=640 w=1180 h=52 label="" key=clip_status tsize=26 tcolor=fff0fb',
        'qlinks "PRESETS" = preset,cc_ch,clip_bars,clip_part']
open(os.path.join(HERE, "layout.conf"), "w").write("\n".join(out) + "\n")
print("params.json: %d params, layout.conf written" % len(params))
