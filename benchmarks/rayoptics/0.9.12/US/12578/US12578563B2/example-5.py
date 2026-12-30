"""Zoom lens, 21 elements, 103 to 388 mm, f/4.72 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d15, d19, d24, d31, d35, d39
    1: (1.5, 2.96781, 45.17538, 1.5, 2.24588, 2.45752, 11.49365, 31.59668),
    2: (55.44587, 20.63888, 22.60012, 7.15032, 1.5, 7.49567, 4.20368, 33.84837),
    3: (84.89443, 36.57284, 1.5, 1.5, 12.31617, 2.15559, 11.07534, 32.31708),
}


def rows(d2, d8, d15, d19, d24, d31, d35, d39):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (151.7547, 7.1, 1.48749),  # 1
        (-2673.8763, d2, None),
        (54.3416, 6.9, 1.43385),
        (395.2695, 0.2, None),
        (254.9799, 1.8, 1.834),  # 5
        (43.7519, 0.4, None),
        (43.1697, 8.3, 1.43385),
        (-1349.8686, d8, None),
        (-103.4436, 1.3, 1.49782),
        (45.2178, 3.581, None),  # 10
        (-607.4954, 1.4, 1.7725),
        (41.2183, 4.653, 2.0509),
        (-2240.9221, 2.123, None),
        (-96.4829, 1.3, 1.72916),
        (190.6832, d15, None),  # 15
        (73.4321, 4.06, 1.497),
        (-1221.9977, 0.2, None),
        (55.1976, 5.041, 1.497),
        (-504.0704, d19, None),
        (47.1382, 3.732, 1.49782),  # 20
        (128.8291, 2.813, None),
        (-148.5282, 1.4, 1.48749),
        (0.0, 3.0, None),
        (0.0, d24, None),
        (84.8184, 1.3, 2.00069),  # 25
        (34.6177, 3.118, None),
        (58.27, 6.75, 1.603),
        (-34.7763, 1.2, 1.834),
        (-82.9878, 1.0, None),
        (40.7807, 2.934, 1.738),  # 30
        (79.4208, d31, None),
        (94.9267, 3.861, 1.72825),
        (-59.6113, 0.724, None),
        (-60.2546, 1.1, 1.83481),
        (38.9513, d35, None),  # 35
        (-97.7819, 2.75, 1.68893),
        (-49.0112, 9.017, None),
        (-38.4972, 1.1, 1.83481),
        (-242.2994, d39, None),
        (94.7874, 4.134, 1.64769),  # 40
        (2526.6166, 32.8, None),  # 41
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
