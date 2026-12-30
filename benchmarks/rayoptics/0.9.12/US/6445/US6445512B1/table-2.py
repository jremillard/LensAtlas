"""Projection television lens with better contrast, 88.8-89.1 mm, F/1.23-1.24, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d12, d16
    1: (1036.1, 37.414, 0.028),
    2: (966.29, 37.819, 0.015),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.1613e-06, 4.5735e-11, 7.0597e-14, -2.6441e-17, 4.8355e-21, -4.1038e-25),
    2: (-5.5055, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -5.9817e-07, 3.0494e-11, -4.0537e-13, 1.4208e-16, 1.2703e-20, -7.4163e-24),
    5: (0.0, -1.6454e-06, 1.0131e-10, 3.0313e-14, -1.7207e-16, 1.4227e-19, -2.9171e-23),
    8: (0.0, -2.3665e-06, 3.8275e-10, -8.2617e-13, 1.344e-16, 1.9749e-19, -4.7339e-23),
    9: (0.0, -2.5734e-06, -1.0864e-09, 1.9629e-13, 4.9055e-17, 7.0842e-20, -1.9655e-23),
    11: (0.0, 1.3602e-06, 7.6108e-10, 1.4933e-12, -1.4939e-15, 6.8027e-19, -1.7042e-22),
    12: (0.0, 2.0592e-06, 2.4475e-09, -1.5705e-12, 2.7816e-15, -1.7939e-18, 3.1821e-22),
    13: (0.0, -3.5626e-06, 7.6203e-09, -9.8331e-12, 6.9844e-15, -2.5972e-18, 4.0852e-22),
}  # fmt: skip


def rows(d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (335.2195, 11.0, 1.49354),  # 1
        (-281.5686, 13.01901, None),
        (0.0, 2.59344, None),
        (253.0301, 8.0, 1.59495),
        (68.2415, 1.55607, None),  # 5
        (97.9238, 23.5, 1.59142),
        (-97.9238, 0.43224, None),
        (68.7895, 10.0, 1.49354),
        (88.5713, 7.32837, None),
        (0.0, 6.91585, None),  # 10
        (-4092.038, 9.0, 1.49354),
        (-128.8796, d12, None),
        (-53.3113, 4.0, 1.49354),
        (-55.0, 9.0, 1.4374),
        (0.0, 14.1, 1.563),  # 15
        (-350.0, d16, None),  # 16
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
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
