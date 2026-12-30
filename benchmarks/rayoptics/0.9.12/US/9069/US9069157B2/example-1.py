"""Projection zoom lens, 14 elements, 1 to 1.945 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d9, d11, d16, d28
    1: (0.0592, 0.0941, 1.0453, 0.0435, 0.0004654451),
    2: (0.5055, 0.0973, 0.5462, 0.0931, 0.0004933149),
    3: (1.0764, 0.1201, 0.0227, 0.0228, 0.0006624092),
}


def rows(d5, d9, d11, d16, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (3.1672, 0.0483, 1.8061),  # 1
        (1.158, 0.1835, 1.60311),
        (9.1711, 0.0047, None),
        (1.2095, 0.168, 1.48749),
        (3.1021, d5, None),  # 5
        (26.8017, 0.0389, 1.7432),
        (1.0484, 0.0652, None),
        (-10.9389, 0.0561, 1.56732),
        (0.8682, d9, None),
        (1.0919, 0.0844, 1.7552),  # 10
        (8.4388, d11, None),
        (1.1362, 0.0525, 1.72825),
        (0.8125, 0.0908, 1.48749),
        (-4.3691, 0.0047, None),
        (2.1082, 0.0634, 1.48749),  # 15
        (-2.5546, d16, None),
        (0.5143, 0.0803, 1.48749),
        (1.6467, 0.0331, None),
        (6.2902, 0.0701, 1.72),
        (1.0603, 0.0138, None),  # 20
        (0.3937, 0.1184, 1.69895),
        (0.2937, 0.0716, None),
        (1.3748, 0.0389, 1.80518),
        (0.4877, 0.1265, None),
        (0.7071, 0.0701, 1.713),  # 25
        (0.0, 0.6821, None),
        (0.0, 0.0467, 1.50847),
        (0.0, d28, None),  # 28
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
