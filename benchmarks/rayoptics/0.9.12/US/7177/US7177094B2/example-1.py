"""Zoom lens, 8 elements, 6.00491 to 14.49908 mm, f/2.8494 to 4.5331. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.3  # no value depends on it

POSITIONS = {  # d8, d14, d16
    1: (14.5976, 1.9999, 5.46534),
    2: (7.77126, 7.34104, 6.96338),
    3: (1.49983, 5.91654, 14.64643),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -0.00035636, 5.2749e-06, -2.9541e-07, 5.5683e-09),
    10: (0.0, -0.00023319, -9.0916e-07, -3.8758e-08, 0.0),
    18: (0.0, 0.00048568, -3.3258e-05, 1.7328e-06, -3.3044e-08),
}  # fmt: skip


def rows(d8, d14, d16):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (14.8444, 1.2, 1.8061),  # 1
        (7.9462, 2.9, None),
        (0.0, 12.5, 1.7859),
        (0.0, 0.41, None),
        (-29.2456, 1.0, 1.8061),  # 5
        (9.2661, 1.0, None),
        (15.5357, 1.82, 1.71736),
        (-23.5495, d8, None),
        (0.0, 1.0, None),
        (8.5761, 2.3, 1.8061),  # 10
        (-36.3441, 0.15, None),
        (15.2953, 2.7, 1.6935),
        (-15.0, 0.8, 1.80518),
        (5.3453, d14, None),
        (16.7201, 1.6, 1.48749),  # 15
        (-486.1483, d16, None),
        (28.4526, 1.7, 1.58313),
        (-34.4702, 0.66, None),
        (0.0, 1.44, 1.54771),
        (0.0, 0.8, None),  # 20
        (0.0, 0.6, 1.51633),
        (0.0, 1.3598, None),  # 22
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
