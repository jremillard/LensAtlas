"""Zoom projection lens for a digital chip, 170.95 to 330.97 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d16, d20
    1: (16973.0, 196.719, 60.449, 316.956),
    2: (16413.0, 94.237, 138.001, 316.993),
    3: (16578.0, 35.717, 224.093, 317.058),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 3.5251e-08, 3.229e-12, -4.3225e-17, 2.0451e-20, -4.9581e-24, 2.7651e-28),
    3: (0.0, -4.1104e-08, -7.3823e-13, 9.6994e-17, 6.1436e-20, -9.4222e-24, -3.0426e-27),
    4: (0.0, -3.8044e-08, -1.9972e-12, 1.1467e-15, -1.8033e-19, -7.736e-24, 1.8761e-27),
    8: (0.0, -7.9932e-08, 1.6498e-13, -8.3436e-15, 3.5489e-18, -5.8447e-22, 3.805e-26),
    9: (0.0, 8.5788e-09, -6.5729e-12, 1.6655e-15, 4.1854e-19, -2.8205e-23, 8.6648e-28),
    15: (0.0, -1.1719e-07, 1.0781e-11, -2.3805e-16, 3.9958e-19, -1.1846e-22, 9.4444e-27),
    16: (0.0, -4.616e-08, 9.1968e-12, 1.8379e-15, -2.1439e-19, -2.083e-23, 3.533e-27),
    17: (0.0, 2.7832e-08, 6.0546e-12, 2.1169e-15, 2.8769e-19, 1.4529e-24, -1.8868e-28),
    18: (0.0, 6.0329e-08, 9.0569e-12, 9.7519e-16, 3.0046e-19, 4.1042e-23, -2.7867e-27),
}  # fmt: skip


def rows(d7, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 17.00229, None),  # 1
        (237.1932, 15.0, 1.49176),
        (90.859, 82.32077, None),
        (-247.2009, 10.0, 1.49176),
        (529.5923, 0.5, None),  # 5
        (187.5174, 13.0, 1.80518),
        (348.1046, d7, None),
        (221.8899, 12.0, 1.49176),
        (1611.4189, 31.52, None),
        (0.0, 31.51422, None),  # 10
        (-272.3091, 7.0, 1.7552),
        (2233.7061, 0.5, None),
        (388.2929, 29.0, 1.5168),
        (-117.0573, 0.5, None),
        (-534.1219, 12.0, 1.49176),  # 15
        (-489.5588, d16, None),
        (-193.4819, 14.0, 1.49176),
        (-124.8392, 0.5, None),
        (-168.382, 8.0, 1.62004),
        (-286.9523, d20, None),  # 20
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
