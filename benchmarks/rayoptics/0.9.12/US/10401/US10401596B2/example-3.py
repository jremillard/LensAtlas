"""Projection zoom lens, 30 elements, 13.841 to 17.46 mm, f/2.428 to 2.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 48
EPD = 0.69  # no value depends on it

POSITIONS = {  # d35, d41, d47, d60
    1: (35.815, 31.055, 21.56, 2.0),
    2: (34.835, 18.98, 25.799, 10.816),
    3: (35.182, 3.046, 28.941, 23.262),
}


def rows(d35, d41, d47, d60):
    """Surfaces 1 to 67: radius (0 is flat), thickness, index."""
    return [
        (113.972, 7.6, 1.6968),  # 1
        (76.145, 12.915, None),
        (96.113, 17.344, 1.7433),
        (237.926, 0.3, None),
        (59.857, 4.6, 1.80518),  # 5
        (42.528, 8.66, None),
        (39.328, 3.1, 1.95375),
        (28.136, 8.267, None),
        (41.274, 2.2, 1.91082),
        (21.795, 13.469, None),  # 10
        (-43.567, 1.902, 1.8061),
        (86.822, 17.143, None),
        (-221.976, 6.68, 1.72916),
        (-47.58, 22.574, None),
        (73.778, 5.069, 1.80518),  # 15
        (-123.734, 26.245, None),
        (-36.482, 1.976, 1.90366),
        (94.586, 2.0, None),
        (112.16, 10.045, 1.437),
        (-32.51, 0.3, None),  # 20
        (53.64, 9.904, 1.437),
        (-68.07, 0.3, None),
        (120.981, 2.1, 1.90366),
        (39.714, 2.13, None),
        (38.063, 12.104, 1.437),  # 25
        (-100.0, 0.3, None),
        (56.07, 7.645, 1.497),
        (-221.973, 5.436, None),
        (-44.497, 2.067, 1.62004),
        (47.674, 18.882, None),  # 30
        (137.809, 9.249, 1.80518),
        (-114.764, 29.928, None),
        (44.973, 9.898, 1.80518),
        (77.388, 8.418, None),
        (0.0, d35, None),  # 35
        (-62.065, 6.379, 1.80518),
        (-39.732, 3.31, None),
        (-31.055, 2.6, 1.59282),
        (-600.834, 18.382, None),
        (-122.509, 9.72, 1.48749),  # 40
        (-38.985, d41, None),
        (3001.226, 6.318, 1.90366),
        (-94.61, 9.768, None),
        (-47.863, 2.24, 1.80518),
        (-110.745, 3.4, None),  # 45
        (-333.913, 5.982, 1.5168),
        (-49.306, d47, None),
        (0.0, 8.835, None),
        (-36.446, 1.773, 1.72916),
        (131.3, 19.199, None),  # 50
        (-206.992, 7.387, 1.437),
        (-45.301, 0.3, None),
        (67.914, 10.615, 1.437),
        (-69.606, 0.521, None),
        (223.533, 7.627, 1.497),  # 55
        (-80.914, 4.105, None),
        (-58.217, 2.4, 1.6968),
        (66.014, 2.682, None),
        (84.544, 10.007, 1.497),
        (-76.823, d60, None),  # 60
        (88.157, 6.451, 1.497),
        (17963.435, 14.316, None),
        (0.0, 85.0, 1.5168),
        (0.0, 5.0, None),
        (0.0, 3.0, 1.48749),  # 65
        (0.0, 1.0, None),
        (0.0, 0.5, None),  # 67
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
