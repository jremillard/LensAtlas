"""Projection television lens fully corrected for color, 6 lenses, f = 138 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d8
    1: (2023.0, 26.25, 28.88),
    2: (3398.0, 29.1, 22.56),
    3: (6981.0, 31.37, 17.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, -2.3232e-07, 4.2953e-12, 2.2237e-15, 2.8556e-18, -1.0121e-21, 5.5278e-26),
    3: (0.0, 2.9504e-08, 8.5467e-12, 5.263e-16, -5.1414e-19, -1.1801e-22, -2.8899e-27),
    4: (0.0, 4.3027e-07, 2.9611e-11, 2.8426e-15, -2.7848e-18, 3.3655e-22, 2.4211e-26),
    7: (0.0, -1.6002e-07, 9.2877e-11, -3.6095e-14, 5.5299e-18, -4.0886e-22, -4.9637e-26),
    8: (0.0, 1.2375e-07, 1.7993e-10, -4.368e-14, 7.2048e-18, 3.8525e-21, -9.0356e-25),
    9: (0.0, 2.1084e-07, -5.0871e-11, 2.6661e-14, -8.8729e-18, 1.0243e-21, 1.6196e-26),
    10: (0.0, 6.6547e-08, 7.6684e-13, -3.3818e-14, 3.4535e-18, 9.2518e-22, -3.0429e-25),
    11: (0.0, -2.0945e-07, -1.0691e-10, 1.6506e-13, 8.3919e-19, -2.3434e-20, 5.7245e-24),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (93.9194, 33.5, 1.49354),  # 1
        (658.9023, 3.5151, None),
        (-548.1886, 9.0, 1.59495),
        (287.3305, d4, None),
        (93.2579, 31.0, 1.64128),  # 5
        (-267.6059, 0.2, None),
        (418.1418, 8.0, 1.59495),
        (93.2263, d8, None),
        (158.239, 18.0, 1.49354),
        (-1011.309, 40.8304, None),  # 10
        (-59.1138, 5.0, 1.49354),
        (-66.5, 7.0, 1.439),
        (0.0, 10.3, 1.537),
        (0.0, -0.0004, None),  # 14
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
