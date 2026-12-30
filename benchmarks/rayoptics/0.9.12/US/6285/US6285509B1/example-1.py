"""Zoom projection lens, 13 elements, 100 to 129.3 mm, f/1.8 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d16, d21, d25
    1: (34.64, 42.21, 27.65, 3.02, 29.045487),
    2: (20.45, 50.54, 22.84, 13.68, 29.047651),
    3: (9.16, 61.65, 14.98, 21.73, 29.047295),
}


def rows(d8, d13, d16, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (257.877, 21.15, 1.51633),  # 1
        (-916.765, 0.6, None),
        (173.203, 6.63, 1.51633),
        (76.58, 32.14, None),
        (-146.753, 6.03, 1.51633),  # 5
        (100.187, 22.59, None),
        (136.079, 9.05, 1.80518),
        (226.085, d8, None),
        (458.458, 8.52, 1.7725),
        (-458.585, 11.97, None),  # 10
        (230.66, 20.02, 1.6968),
        (-92.414, 4.22, 1.80518),
        (-204.747, d13, None),
        (-117.639, 3.92, 1.51633),
        (117.639, 9.65, 1.80518),  # 15
        (145.223, d16, None),
        (-443.581, 31.26, 1.6968),
        (-64.074, 6.03, 1.80518),
        (-131.339, 0.6, None),
        (2090.52, 16.52, 1.60311),  # 20
        (-220.342, d21, None),
        (186.134, 18.37, 1.60311),
        (-4345.838, 20.25, None),
        (0.0, 96.48, 1.51633),
        (0.0, d25, None),  # 25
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
