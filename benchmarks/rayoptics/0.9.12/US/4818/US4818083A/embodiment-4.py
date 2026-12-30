"""Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d18, d23, d27
    1: (1.0, 31.852, 24.932, 3.0, 6.783475),
    2: (19.076, 13.776, 21.747, 6.185, 6.783769),
    3: (31.852, 1.0, 25.234, 2.698, 6.783952),
}


def rows(d6, d11, d18, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (144.0963, 1.5, 1.80518),  # 1
        (55.0145, 0.16, None),
        (56.7336, 7.2, 1.60311),
        (-163.8458, 0.15, None),
        (39.2075, 5.1, 1.60311),  # 5
        (130.5878, d6, None),
        (65.393, 1.0, 1.7725),
        (16.0137, 6.5, None),
        (-20.56, 1.0, 1.6779),
        (24.3845, 3.4, 1.84666),  # 10
        (-243.3111, d11, None),
        (239.6682, 2.4, 1.7725),
        (-104.3267, 1.0, None),
        (0.0, 3.0, None),
        (98.7511, 3.2, 1.7725),  # 15
        (-73.8104, 1.3, None),
        (-34.9115, 1.2, 1.84666),
        (-79.1788, d18, None),
        (236.7931, 3.7, 1.7725),
        (-49.2961, 0.15, None),  # 20
        (36.8956, 7.4, 1.6968),
        (-28.4243, 1.2, 1.84666),
        (-740.9855, d23, None),
        (0.0, 14.0, 1.51633),
        (0.0, 1.0, None),  # 25
        (0.0, 6.0, 1.51633),
        (0.0, d27, None),  # 27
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
