"""Zoom lens, 14 elements, 1 to 5.7 mm, f/2 to 2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.11, 2.0, 0.2, 0.8714065),
    2: (1.42, 0.42, 0.47, 0.8727929),
    3: (1.94, 0.25, 0.12, 0.8694292),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (6.766, 0.131, 1.80518),  # 1
        (2.968, 0.585, 1.51633),
        (-6.02, 0.02, None),
        (2.336, 0.282, 1.60311),
        (5.996, d5, None),  # 5
        (8.529, 0.08, 1.6968),
        (1.095, 0.272, None),
        (-1.317, 0.07, 1.6968),
        (1.317, 0.252, 1.84666),
        (57.505, d10, None),  # 10
        (-2.356, 0.08, 1.6968),
        (-35.687, d12, None),
        (6.517, 0.272, 1.71299),
        (-2.233, 0.333, None),
        (0.0, 0.182, None),  # 15
        (3.944, 0.242, 1.62299),
        (-5.33, 0.118, None),
        (-1.62, 0.09, 1.80518),
        (-12.394, 0.015, None),
        (4.276, 0.262, 1.67003),  # 20
        (-2.993, 1.338, None),
        (1.825, 0.07, 1.80518),
        (1.201, 0.072, None),
        (2.19, 0.242, 1.65844),
        (-4.004, 0.505, None),  # 25
        (0.0, 0.606, 1.51633),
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
