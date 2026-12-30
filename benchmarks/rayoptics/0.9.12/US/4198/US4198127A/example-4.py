"""Zoom lens, 12 elements, 70 to 136 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18, d24
    1: (65.46, 2.04, 79.61306),
    2: (25.65, 2.04, 100.0404),
    3: (1.06, 2.04, 124.5561),
}


def rows(d8, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (189.551, 8.0, 1.72916),  # 1
        (-919.436, 0.2, None),
        (1170.419, 3.0, 1.834),
        (45.376, 13.29, None),
        (-213.975, 2.8, 1.60311),  # 5
        (246.255, 4.95, None),
        (82.92, 6.5, 1.80518),
        (476.18, d8, None),
        (80.606, 6.0, 1.7725),
        (-448.217, 0.2, None),  # 10
        (78.398, 4.3, 1.67),
        (133.508, 0.2, None),
        (58.415, 4.2, 1.6968),
        (107.304, 7.28, None),
        (-193.509, 12.0, 1.80518),  # 15
        (44.121, 6.16, None),
        (246.478, 5.0, 1.67),
        (-65.697, d18, None),
        (5400.802, 4.2, 1.59551),
        (-79.115, 0.2, None),  # 20
        (-89.33, 2.0, 1.816),
        (61.503, 1.2, None),
        (75.508, 4.5, 1.804),
        (-323.125, d24, None),  # 24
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
