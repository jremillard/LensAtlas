"""Infrared zoom telescope with mirrors and germanium lenses, f = 750 to 3010 mm, F/1.5 to F/6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d8, d10, d12, d13
    1: (613.819, 277.11, 107.703, 11.203, 10.004, 58.081),
    2: (638.988, 245.098, 62.225, 16.599, 9.969, 105.037),
    3: (559.611, 259.858, 39.808, 18.702, 9.965, 189.95),
    4: (524.552, 272.413, 2.705, 20.889, 9.958, 247.502),
}


def rows(d4, d6, d8, d10, d12, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-1782.818, -625.945, "mirror"),  # 1
        (13177.7, -20.0, 4.003073),
        (-3439.984, 20.0, "mirror"),
        (13177.7, d4, None),
        (1614.909, 20.0, 4.003073),  # 5
        (-3963.493, d6, None),
        (-92.815, 24.0, 4.003073),
        (-98.305, d8, None),
        (105.429, 24.0, 4.003073),
        (227.389, d10, None),  # 10
        (426.239, 20.0, 4.003073),
        (108.985, d12, None),
        (0.0, d13, None),
        (49.464, 20.0, 4.003073),
        (65.014, 14.076, None),  # 15
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = abs(focal_length(lens))
print(json.dumps(out))
