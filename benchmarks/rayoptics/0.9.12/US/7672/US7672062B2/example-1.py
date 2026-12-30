"""Zoom projection lens, 15 elements, focal length 1 to 1.4, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d16, d18, d33
    1: (0.051, 0.7576, 0.4022, 0.3084, -2.09675e-05),
    2: (0.3795, 0.4941, 0.4004, 0.2453, -1.06662e-05),
    3: (0.6824, 0.2415, 0.3861, 0.2092, 4.2635e-06),
}


def rows(d6, d12, d16, d18, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (15.0889, 0.0875, 1.80518),  # 1
        (2.4438, 0.1197, None),
        (2.5985, 0.3392, 1.7859),
        (22.1825, 0.0068, None),
        (3.4228, 0.2623, 1.7859),  # 5
        (0.0, d6, None),
        (3.1024, 0.0602, 1.497),
        (1.0215, 0.3665, None),
        (-3.9881, 0.0545, 1.497),
        (0.9041, 0.0618, None),  # 10
        (0.9505, 0.182, 1.72916),
        (2.3695, d12, None),
        (-2.932, 0.0391, 1.62041),
        (1.1885, 0.2185, None),
        (2.819, 0.0619, 1.713),  # 15
        (0.0, d16, None),
        (3.5909, 0.0994, 1.80518),
        (-6.8763, d18, None),
        (0.0, 1.1609, None),
        (-17.7257, 0.0759, 1.804),  # 20
        (3.1158, 0.0344, None),
        (3.2657, 0.1734, 1.497),
        (-2.3866, 0.0071, None),
        (7.3812, 0.2529, 1.497),
        (-1.4253, 0.0579, None),  # 25
        (-1.3622, 0.0536, 1.80518),
        (-2.8456, 0.0068, None),
        (6.8156, 0.1416, 1.497),
        (-3.2576, 0.2799, None),
        (3.8328, 0.1148, 1.51633),  # 30
        (-37.8948, 0.4763, None),
        (0.0, 2.3, 1.68893),
        (0.0, d33, None),  # 33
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
