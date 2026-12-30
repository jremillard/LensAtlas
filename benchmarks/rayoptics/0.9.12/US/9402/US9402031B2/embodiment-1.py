"""Zoom lens, 25 elements, 7.75 to 158.92 mm, f/1.97 to 2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 0.39  # no value depends on it

POSITIONS = {  # d16, d25, d28, d49
    1: (2.54, 52.94, 4.85, 8.561315),
    2: (53.69, 5.33, 1.3, 8.589566),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    17: (-1423.17, -1.70244e-05, 2.42691e-05, -8.87838e-07, 2.07125e-08, 3.54916e-09, -2.99279e-10, -2.03856e-11, 1.82448e-12, 6.48534e-14, -5.10871e-15),
    22: (1.16467, 1.52428e-05, 4.03194e-10, 6.95654e-07, -6.72369e-08, 3.41581e-09, -6.80698e-10, 1.2615e-10, -1.01218e-12, -1.04016e-12, 6.22703e-14),
}  # fmt: skip


def rows(d16, d25, d28, d49):
    """Surfaces 1 to 49: radius (0 is flat), thickness, index."""
    return [
        (-4582.019, 3.12, 1.7725),  # 1
        (285.861, 7.94, None),
        (-291.035, 2.9, 1.64),
        (163.67, 5.06, None),
        (384.779, 4.53, 1.5924),  # 5
        (-3148.795, 0.15, None),
        (301.105, 2.6, 1.80518),
        (108.596, 0.13, None),
        (109.985, 17.48, 1.43387),
        (-143.309, 16.99, None),  # 10
        (153.806, 9.85, 1.43387),
        (-219.325, 0.15, None),
        (98.446, 9.74, 1.43387),
        (-1360.889, 0.15, None),
        (60.321, 9.0, 1.5924),  # 15
        (162.713, d16, None),
        (361.7, 1.0, 1.883),
        (15.33, 5.44, None),
        (-91.257, 6.22, 1.80809),
        (-13.763, 0.75, 1.816),  # 20
        (38.647, 0.15, None),
        (27.098, 5.67, 1.56732),
        (-29.387, 2.34, None),
        (-15.582, 0.75, 1.883),
        (-26.648, d25, None),  # 25
        (-29.548, 0.75, 1.816),
        (66.816, 4.02, 1.92286),
        (-339.887, d28, None),
        (0.0, 1.3, None),
        (-146.687, 4.4, 1.67003),  # 30
        (-29.728, 0.14, None),
        (62.326, 2.32, 1.51823),
        (149.762, 0.16, None),
        (42.43, 6.99, 1.48749),
        (-42.419, 1.15, 1.883),  # 35
        (1125.326, 35.3, None),
        (50.594, 5.53, 1.48749),
        (-90.635, 0.36, None),
        (43.081, 1.0, 1.883),
        (16.13, 6.47, 1.50127),  # 40
        (40.0, 0.5, None),
        (31.955, 8.14, 1.50127),
        (-25.916, 1.0, 1.883),
        (84.109, 2.28, None),
        (44.649, 8.1, 1.51633),  # 45
        (-28.738, 4.5, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, d49, None),  # 49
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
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
# From surface 46, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[45:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 46, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[45:-1])
print(json.dumps(out))
