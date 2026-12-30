"""Zoom lens, 14 elements, 1 to 5.6 mm, f/1.4 to 1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.1334, 2.2631, 0.2014, 0.756386),
    2: (2.1555, 0.306, 0.1364, 0.757538),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (7.756, 0.134, 1.80518),  # 1
        (3.442, 0.591, 1.51633),
        (-9.531, 0.016, None),
        (2.763, 0.386, 1.60311),
        (11.218, d5, None),  # 5
        (14.307, 0.086, 1.713),
        (1.215, 0.312, None),
        (-1.631, 0.086, 1.713),
        (1.631, 0.257, 1.84666),
        (-82.069, d10, None),  # 10
        (-2.373, 0.096, 1.713),
        (-14.802, d12, None),
        (12.778, 0.419, 1.6968),
        (-2.092, 0.107, None),
        (0.0, 0.214, None),  # 15
        (3.733, 0.333, 1.65844),
        (-7.603, 0.144, None),
        (-2.384, 0.107, 1.80518),
        (-13.781, 0.016, None),
        (3.216, 0.236, 1.65844),  # 20
        (26.338, 1.719, None),
        (9.547, 0.086, 1.80518),
        (1.909, 0.065, None),
        (3.035, 0.333, 1.56384),
        (-3.035, 0.016, None),  # 25
        (2.109, 0.3, 1.51742),
        (-11.863, 0.429, None),
        (0.0, 0.591, 1.51633),
        (0.0, d29, None),  # 29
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
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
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
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
