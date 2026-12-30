"""Zoom lens, 10 elements, 2.87 to 9.88 mm, f/1.61 to 2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.14  # no value depends on it

POSITIONS = {  # d10, d11, d19
    1: (22.68, 9.52, 5.0),
    2: (3.92, 5.28, 9.24),
    3: (1.49, 1.04, 13.48),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    9: (-0.295489, -0.00012549, -0.000136713, 5.64304e-07, 8.00999e-06, -1.07116e-06, 1.41212e-09, -1.72646e-09, 4.21284e-10, 1.95283e-10, -1.34378e-12, -4.24662e-13, -2.04555e-13, -1.38344e-13, -8.10365e-15, 3.38197e-15, 2.13816e-16, 1.85399e-17, -6.99641e-18),
    10: (52.0756, -9.2265e-05, -0.000179172, 1.24964e-05, 7.16013e-07, -4.50657e-08, -8.3148e-09, -3.55383e-09, -2.3113e-10, 2.12494e-11, 6.5912e-12, -1.04168e-12, 2.37935e-13, 1.2658e-14, -7.66392e-15, 7.48268e-16, -5.48901e-17, -5.41483e-18, 9.33221e-19),
    12: (1.13233, 0.000185136, -0.00037118, 5.91714e-05, -5.71101e-06, -3.23915e-06, 1.92987e-07, 3.19566e-07, -5.83721e-08, -6.92501e-09, -5.29505e-10, 7.12424e-10, 3.16203e-11, -1.02825e-11, -3.83181e-12, -2.98609e-13, 6.62196e-14, 4.59294e-14, -6.17031e-15),
    13: (-378515.0, 0.000229414, 0.000915071, -0.000330492, 0.000113061, -8.9209e-06, -1.57598e-06, -7.63497e-08, 8.53844e-08, 1.19681e-08, -3.20927e-09, 1.71345e-10, -1.2627e-10, 6.72053e-12, 3.52704e-12, 2.53314e-13, -3.94164e-14, -2.2623e-14, 2.559e-15),
}  # fmt: skip


def rows(d10, d11, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (24.51, 4.0, 1.7725),  # 1
        (14.8024, 3.31, None),
        (20.2555, 4.0, 1.72916),
        (9.7018, 3.63, None),
        (24.7134, 0.9, 1.72916),  # 5
        (8.1004, 4.47, None),
        (-45.6852, 1.92, 2.03796),
        (-17.9971, 0.14, None),
        (-17.7204, 2.13, 1.66134),
        (-58.9721, d10, None),  # 10
        (0.0, d11, None),
        (8.3708, 2.61, 1.56865),
        (464.6324, 0.1, None),
        (26.944, 0.8, 1.76615),
        (7.4144, 5.59, 1.497),  # 15
        (-10.2177, 0.1, None),
        (21.0849, 0.87, 1.84483),
        (5.8857, 4.0, 1.497),
        (-558.9056, d19, None),
        (0.0, 1.5, 1.51633),  # 20
        (0.0, 1.37, None),  # 21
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
