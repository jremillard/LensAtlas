"""Zoom lens, 10 elements, 2.9 to 10 mm, f/1.46 to 2.90. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.14  # no value depends on it

POSITIONS = {  # d10, d11, d19
    1: (14.17, 10.22, 5.0),
    2: (0.84, 5.59, 9.63),
    3: (0.27, 0.96, 14.26),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    9: (0.97935, -0.000261195, -2.78349e-05, 2.77179e-06, 4.55382e-07, -1.46739e-07, 1.79701e-08, -2.58669e-09, -1.32127e-10, -1.09629e-11, 7.62891e-13, 4.49552e-14, -4.67291e-14, 6.07865e-15, 1.56716e-15, -7.63225e-16, 2.29441e-17, -1.87899e-19, -6.3067e-19),
    10: (58.4702, -0.000260637, -5.72452e-05, -9.94304e-07, 3.80916e-07, -2.67749e-08, 1.25689e-08, 2.43783e-10, -2.33117e-10, -2.30893e-11, -3.25038e-12, -9.18148e-13, -5.77743e-14, 1.32855e-15, -1.29741e-15, 1.50066e-16, 7.38087e-17, 2.70688e-17, -4.20799e-18),
    12: (1.60936, 9.7749e-05, -0.000424224, 4.08898e-05, -7.73186e-06, -3.86456e-06, 1.97928e-07, 3.11689e-07, -5.86781e-08, -7.32892e-09, -6.15629e-10, 7.00323e-10, 2.94619e-11, -1.0675e-11, -3.82655e-12, -2.82871e-13, 6.75747e-14, 4.54579e-14, -6.15656e-15),
    13: (-371837.0, 0.000315654, 0.000829776, -0.000337792, 0.000105298, -8.93777e-06, -1.61128e-06, -6.52667e-08, 8.10244e-08, 1.09439e-08, -3.35176e-09, 1.56652e-10, -1.28614e-10, 6.74671e-12, 3.46305e-12, 2.62452e-13, -3.35941e-14, -2.22295e-14, 2.32962e-15),
}  # fmt: skip


def rows(d10, d11, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (27.7277, 4.0, 1.7859),  # 1
        (12.1543, 2.53, None),
        (15.9081, 1.83, 1.90366),
        (8.8315, 5.45, None),
        (-41.4438, 0.9, 1.81568),  # 5
        (12.3259, 1.26, None),
        (24.479, 3.05, 1.84666),
        (-22.2264, 0.44, None),
        (-20.0675, 1.04, 1.79594),
        (-58.686, d10, None),  # 10
        (0.0, d11, None),
        (9.2899, 2.38, 1.497),
        (400.2794, 0.1, None),
        (23.4713, 0.97, 1.74513),
        (9.0032, 4.5, 1.497),  # 15
        (-10.1392, 1.01, None),
        (22.5958, 2.26, 1.78748),
        (5.5265, 2.96, 1.497),
        (-74.5264, d19, None),
        (0.0, 1.5, 1.51633),  # 20
        (0.0, 0.93, None),  # 21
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
