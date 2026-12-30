"""Projection television lens with 9 lenses, for several screen sizes, f = 138.71 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d11, d13
    1: (3354.0, 23.99, 32.17, 17.86),
    2: (8553.7, 23.76, 34.14, 12.28),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.01526, -3.9373e-07, 2.0335e-11, -7.1896e-15, 6.998e-19),
    2: (0.0, -1.8762e-07, 8.6018e-11, -8.6059e-15, 2.4086e-20),
    3: (0.0, 1.4514e-06, -1.3853e-10, 1.6091e-14, -3.0777e-19),
    4: (0.0, 1.0968e-06, -1.7785e-10, 1.6292e-14, 3.3373e-19),
    12: (0.0, 4.6467e-07, -3.0623e-11, -8.4663e-15, -4.5056e-19),
    13: (0.0, 6.866e-07, -3.3349e-11, 6.945e-15, -2.9246e-18),
    14: (0.0, -6.5295e-07, 1.3049e-10, -1.9776e-15, 1.0655e-18),
    15: (0.0, -6.2223e-07, 2.0188e-11, 4.361e-14, -1.2237e-17),
    16: (0.0, -2.1305e-07, 8.0566e-11, 3.7669e-14, -1.0525e-17),
}  # fmt: skip


def rows(d2, d11, d13):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (268.6, 9.0, 1.4935),  # 1
        (2802.7, d2, None),
        (-103.01, 8.0, 1.4935),
        (-148.37, 17.1, None),
        (162.42, 31.48, 1.5914),  # 5
        (-175.57, 6.0, 1.8126),
        (0.0, 0.9, None),
        (296.5, 12.23, 1.5914),
        (-816.18, 1.0, None),
        (156.13, 14.5, 1.4935),  # 10
        (2439.2, d11, None),
        (2986.5, 6.0, 1.4935),
        (797.35, d13, None),
        (1094.7, 6.0, 1.4935),
        (-1595.2, 36.81, None),  # 15
        (-60.493, 4.0, 1.4935),
        (-155.54, 8.0, 1.4335),
        (0.0, 6.5, 1.571),
        (0.0, 0.0, None),  # 19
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["bf_1"] = None  # this program cannot calculate it
out["bf_2"] = None  # this program cannot calculate it
print(json.dumps(out))
