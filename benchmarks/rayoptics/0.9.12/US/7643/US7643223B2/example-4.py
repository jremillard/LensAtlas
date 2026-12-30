"""Folded zoom lens for flat cameras, 5.07 to 19.5 mm, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d14, d19
    1: (0.6, 7.66, 10.45, 2.9),
    2: (4.29, 3.98, 6.34, 6.99),
    3: (7.78, 0.5, 1.05, 12.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.7072e-06, -4.77883e-06, 2.63447e-07, -5.49536e-09),
    6: (0.0, 9.65912e-05, -2.86497e-06, 1.77246e-07, -4.17301e-09),
    12: (0.0, 0.0013632, 4.54543e-06, 9.34431e-06, 0.0),
    13: (0.0, 0.00203644, -5.56638e-06, 1.59247e-05, 0.0),
    15: (0.0, -0.000288102, -3.59977e-05, 2.96404e-06, -1.34151e-07),
    16: (0.0, -7.82012e-05, -3.28073e-05, 2.55029e-06, -1.13782e-07),
    20: (0.0, -4.0715e-05, 3.37619e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d14, d19):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.8, 2.00069),  # 1
        (11.678, 2.17, None),
        (0.0, 8.4, 1.90366),
        (0.0, 0.16, None),
        (16.037, 2.64, 1.76802),  # 5
        (-15.692, d6, None),
        (-57.513, 0.7, 1.883),
        (11.157, 1.05, None),
        (-21.049, 1.62, 1.92286),
        (-6.983, 0.7, 1.883),  # 10
        (237.248, d11, None),
        (6.832, 1.23, 1.55087),
        (18.866, 0.63, None),
        (0.0, d14, None),
        (8.327, 2.44, 1.55087),  # 15
        (-28.146, 0.15, None),
        (8.647, 2.66, 1.883),
        (-39.717, 0.74, 2.00069),
        (4.56, d19, None),
        (10.171, 2.94, 1.497),  # 20
        (-121.543, 2.49, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 25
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
