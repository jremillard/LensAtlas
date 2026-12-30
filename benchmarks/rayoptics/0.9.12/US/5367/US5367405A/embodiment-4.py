"""Projection television lens with 9 lenses, for several screen sizes, f = 139.87 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d11, d13
    1: (3350.0, 22.67, 31.46, 17.86),
    2: (8614.2, 22.43, 33.66, 12.16),
    3: (1731.9, 22.89, 28.67, 25.89),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.02453, -3.7946e-07, 5.5088e-12, -7.257e-15, 6.9096e-19),
    2: (0.0, -1.7894e-07, 7.6741e-11, -8.7384e-15, 3.0338e-20),
    3: (0.0, 1.5134e-06, -1.4667e-10, 1.5732e-14, -3.184e-19),
    4: (0.0, 1.1665e-06, -1.9316e-10, 1.6418e-14, 3.4118e-19),
    12: (0.0, 3.9724e-07, -3.281e-11, -8.3365e-15, -4.4829e-19),
    13: (0.0, 6.0639e-07, -2.6792e-11, 6.9682e-15, -2.9251e-18),
    14: (0.0, -6.0736e-07, 1.2929e-10, -1.9906e-15, 1.0659e-18),
    15: (0.0, -4.8753e-07, 2.2583e-11, 4.363e-14, -1.2237e-17),
    16: (0.0, -2.1894e-07, 7.887e-11, 3.7675e-14, -1.0525e-17),
}  # fmt: skip


def rows(d2, d11, d13):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (179.71, 9.0, 1.4935),  # 1
        (-1416.9, d2, None),
        (-103.01, 8.0, 1.4935),
        (-148.37, 18.42, None),
        (-836.09, 6.0, 1.8126),  # 5
        (205.27, 17.74, 1.5914),
        (-883.78, 0.9, None),
        (137.81, 20.17, 1.5914),
        (-637.23, 1.0, None),
        (156.13, 14.5, 1.4935),  # 10
        (2439.2, d11, None),
        (2986.5, 6.0, 1.4935),
        (797.35, d13, None),
        (-13879.0, 6.0, 1.4935),
        (-1017.1, 36.58, None),  # 15
        (-59.545, 4.0, 1.4935),
        (-62.587, 8.0, 1.4335),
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
out["bf_1"] = None  # this program cannot calculate it
out["bf_2"] = None  # this program cannot calculate it
out["bf_3"] = None  # this program cannot calculate it
print(json.dumps(out))
