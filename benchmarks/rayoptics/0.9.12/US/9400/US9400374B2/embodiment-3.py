"""Zoom lens, 28 elements, 9.8 to 646.8 mm, f/1.8 to 3.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 36
EPD = 0.49  # no value depends on it

POSITIONS = {  # d12, d21, d23, d35
    1: (2.61, 1.6, 243.58, 2.14),
    2: (30.97, 3.85, 210.2, 4.91),
    3: (117.61, 1.64, 105.47, 25.22),
    4: (160.16, 1.6, 1.22, 86.96),
}


def rows(d12, d21, d23, d35):
    """Surfaces 1 to 55: radius (0 is flat), thickness, index."""
    return [
        (601.71, 18.63, 1.497),  # 1
        (-681.514, 1.09, None),
        (-757.946, 5.0, 1.83481),
        (366.888, 3.61, None),
        (387.822, 23.63, 1.43387),  # 5
        (-730.15, 19.99, None),
        (323.116, 22.65, 1.43387),
        (-2068.334, 0.25, None),
        (258.092, 19.76, 1.43387),
        (2373.511, 0.25, None),  # 10
        (171.734, 14.21, 1.497),
        (299.011, d12, None),
        (205.037, 1.85, 1.816),
        (51.382, 8.19, None),
        (-199.814, 1.76, 1.765),  # 15
        (176.048, 5.63, None),
        (-69.165, 1.76, 1.816),
        (100.741, 7.85, 1.92286),
        (-67.278, 0.78, None),
        (-67.542, 2.04, 1.883),  # 20
        (210.073, d21, None),
        (310.699, 2.73, 1.7725),
        (1323.13, d23, None),
        (483.432, 8.6, 1.5924),
        (-129.075, 0.2, None),  # 25
        (211.548, 11.12, 1.48749),
        (-140.273, 2.38, None),
        (-101.177, 2.5, 1.72047),
        (-128.521, 0.2, None),
        (110.493, 3.07, 1.84666),  # 30
        (63.127, 0.12, None),
        (61.503, 15.77, 1.497),
        (-916.634, 0.2, None),
        (138.855, 8.37, 1.48749),
        (1006.675, d35, None),  # 35
        (0.0, 4.5, None),
        (-68.512, 1.8, 1.816),
        (57.005, 0.2, None),
        (35.952, 6.11, 1.80809),
        (162.931, 5.06, None),  # 40
        (-53.106, 2.0, 1.883),
        (82.782, 21.49, 1.80518),
        (-953.879, 4.85, None),
        (5505.229, 6.77, 1.62041),
        (-72.095, 0.2, None),  # 45
        (-372.556, 2.1, 1.834),
        (45.784, 7.6, 1.62041),
        (-45.562, 0.2, None),
        (113.998, 6.99, 1.48749),
        (-37.292, 2.1, 1.834),  # 50
        (-123.641, 0.2, None),
        (117.711, 3.26, 1.62041),
        (-295.058, 2.0, None),
        (0.0, 55.5, 1.51633),
        (0.0, 9.56, None),  # 55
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
