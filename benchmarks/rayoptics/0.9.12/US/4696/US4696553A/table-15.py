"""Zoom lens, 17 elements, 1 to 6.07 mm, f/1.4 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d31
    1: (0.195, 1.726, 0.059, 2.208, 1.184112),
    2: (1.341, 0.58, 2.259, 1.153, 1.188805),
    3: (1.832, 0.089, 3.812, 0.091, 1.198806),
}


def rows(d5, d10, d16, d19, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (9.638, 0.18, 1.80518),  # 1
        (4.344, 0.59, 1.51633),
        (-10.699, 0.01, None),
        (5.02, 0.27, 1.6968),
        (18.938, d5, None),  # 5
        (8.375, 0.09, 1.7725),
        (1.695, 0.51, None),
        (-2.082, 0.09, 1.713),
        (2.508, 0.36, 1.84666),
        (-27.927, d10, None),  # 10
        (10.671, 0.36, 1.7725),
        (-3.84, 0.01, None),
        (3.006, 0.57, 1.6968),
        (-3.163, 0.09, 1.84666),
        (18.363, 0.09, None),  # 15
        (0.0, d16, None),
        (-3.577, 0.09, 1.7725),
        (1.616, 0.23, 1.80518),
        (4.225, d19, None),
        (-32.212, 0.36, 1.60311),  # 20
        (-2.887, 0.01, None),
        (3.138, 0.36, 1.60311),
        (199.352, 0.01, None),
        (2.552, 0.32, 1.60311),
        (6.426, 0.36, None),  # 25
        (-2.764, 0.09, 1.84666),
        (4.142, 0.18, None),
        (12.869, 0.32, 1.6968),
        (-3.697, 0.01, None),
        (3.179, 0.55, 1.6968),  # 30
        (-4.132, d31, None),  # 31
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
