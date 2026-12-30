"""Zoom lens, 24 elements, 9.61 to 249.07 mm, f/1.8 to 3.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 0.48  # no value depends on it

POSITIONS = {  # d12, d20, d23, d28
    1: (1.02, 71.37, 3.24, 4.64),
    2: (41.16, 14.25, 18.97, 5.89),
    3: (64.29, 2.56, 0.78, 12.66),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    13: (-2.00502, 3.8073e-06, 1.20614e-08, -6.29626e-10, 1.48952e-11, -1.80263e-13, 1.01064e-15, -2.09742e-18),
    25: (2.00037, 1.55499e-06, -2.04172e-10, -4.31101e-13, 2.12996e-14, -1.5633e-16, 4.56206e-19, -4.80126e-22),
}  # fmt: skip


def rows(d12, d20, d23, d28):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-257.691, 1.5, 1.76634),  # 1
        (221.635, 2.4, None),
        (334.07, 8.57, 1.43387),
        (-186.688, 0.2, None),
        (340.417, 6.51, 1.43387),  # 5
        (-340.417, 11.2, None),
        (180.401, 6.35, 1.43387),
        (2101.988, 0.15, None),
        (134.978, 10.08, 1.43387),
        (-464.396, 0.5, None),  # 10
        (66.474, 7.69, 1.59522),
        (130.178, d12, None),
        (175.26, 0.85, 2.0509),
        (16.807, 4.85, None),
        (-27.316, 0.6, 1.883),  # 15
        (82.067, 6.0, 1.89286),
        (-13.384, 0.65, 2.001),
        (-199.205, 0.18, None),
        (79.364, 2.74, 1.76182),
        (-82.334, d20, None),  # 20
        (-51.897, 0.9, 1.95375),
        (118.334, 2.81, 1.92286),
        (-132.642, d23, None),
        (79.108, 5.71, 1.90525),
        (-106.071, 0.15, None),  # 25
        (66.106, 1.1, 1.89286),
        (30.199, 7.32, 1.59522),
        (-311.245, d28, None),
        (0.0, 2.97, None),
        (-84.23, 2.45, 1.80518),  # 30
        (-43.498, 0.9, 1.7725),
        (-336.92, 35.0, None),
        (98.516, 3.93, 1.84666),
        (-107.493, 3.94, None),
        (1150.566, 0.9, 2.001),  # 35
        (27.79, 4.29, 1.497),
        (340.779, 0.2, None),
        (61.773, 6.28, 1.48749),
        (-28.037, 0.9, 1.883),
        (-87.86, 0.17, None),  # 40
        (56.631, 4.81, 1.48749),
        (-50.104, 4.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 9.39, None),  # 45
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
