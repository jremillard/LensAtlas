"""Zoom lens, 16 elements, 14.42 to 33.95 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.72  # no value depends on it

POSITIONS = {  # d8, d13, d14, d17, d21, d30
    1: (31.42, 6.31, 13.63, 1.6, 5.71, 13.987553),
    2: (9.05, 12.75, 3.36, 11.87, 0.11, 22.364335),
    3: (1.5, 6.43, 0.99, 14.24, -0.94, 34.720211),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 9.1252e-06, -1.43067e-08, 4.34473e-11, -8.7455e-14, 1.02636e-16, -6.44042e-20, 1.67901e-23),
    2: (-0.885623, 7.78378e-07, -8.44963e-09, -1.15336e-10, 9.37797e-13, -2.65612e-15, 2.28755e-18, 0.0),
    3: (0.0, -1.0177e-05, -1.38555e-07, 1.18997e-09, -3.41397e-12, 3.80258e-15, 2.87549e-19, -2.70841e-21),
    4: (0.0, 3.81222e-06, -1.41511e-07, 1.65123e-09, -6.55657e-12, 1.50883e-14, -1.54177e-17, 0.0),
    27: (0.0, -7.03421e-05, 2.08994e-07, -9.63701e-10, 4.95291e-12, -1.1279e-14, 1.00977e-17, -1.70404e-20),
    28: (0.0, -5.18294e-05, 2.16163e-07, -6.004e-10, 2.09888e-12, -3.36889e-15, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d14, d17, d21, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (3000.0, 2.85, 1.58313),  # 1
        (17.54, 12.7, None),
        (1820.669, 2.25, 1.854),
        (75.488, 6.6, None),
        (-57.046, 1.2, 1.59522),  # 5
        (60.96, 0.15, None),
        (44.761, 5.23, 1.85478),
        (-512.578, d8, None),
        (65.327, 2.45, 1.80518),
        (320.558, 0.15, None),  # 10
        (46.06, 1.0, 1.89286),
        (24.356, 6.0, 1.54072),
        (-420.699, d13, None),
        (0.0, d14, None),
        (29.688, 1.2, 2.00069),  # 15
        (20.101, 9.16, 1.53775),
        (-79.29, d17, None),
        (-60.63, 3.72, 1.95906),
        (-22.291, 0.75, 1.85026),
        (137.589, 3.56, None),  # 20
        (0.0, d21, None),
        (32.425, 10.45, 1.497),
        (-45.606, 0.15, None),
        (44.2, 9.57, 1.497),
        (-32.406, 1.2, 2.0509),  # 25
        (186.787, 4.37, None),
        (-88.663, 2.1, 1.854),
        (-1000.0, 0.15, None),
        (135.867, 2.79, 1.92286),
        (-819.517, d30, None),  # 30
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
