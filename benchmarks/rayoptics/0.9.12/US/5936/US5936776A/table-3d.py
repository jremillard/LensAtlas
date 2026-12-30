"""Focusable projection lens for large screens, cathode ray tube, 131-135 mm, F/1.17-1.22, table 3D. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d15, d19
    1: (1975.52, 1.7, 18.44, -0.008),
    2: (3009.08, 1.2, 15.87, 0.0),
    3: (5351.86, 0.6, 13.79, -0.001),
    4: (7682.22, 0.4, 13.0, -0.007),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 1.0119e-07, -3.5184e-11, -1.2054e-15, 1.8548e-19, -9.1683e-22, 6.1595e-26),
    2: (0.0, 2.1258e-07, -7.1908e-11, -6.7969e-15, 2.6263e-18, -4.8371e-22, -2.4715e-27),
    3: (1.4, -8.2429e-07, 1.8867e-11, -1.7902e-14, 1.0207e-17, -1.3591e-21, 2.6542e-26),
    4: (0.0, -9.6081e-07, 4.9746e-11, 3.0592e-14, -9.477e-18, 1.1908e-21, -1.1959e-25),
    11: (90.0, 5.6055e-07, -1.7961e-11, 1.6771e-14, -1.5644e-17, 5.7995e-21, -1.5444e-24),
    12: (0.0, 4.4506e-07, 1.5044e-11, -5.5971e-14, 2.7733e-17, -1.1835e-20, 8.0704e-25),
    14: (0.0, -3.2974e-06, -3.6947e-10, 6.3662e-13, -4.1618e-16, 1.0864e-19, -3.991e-24),
    15: (-12.0, -2.7996e-06, 6.766e-11, 9.4756e-14, 1.9549e-17, -2.6809e-20, 7.8795e-24),
    16: (0.0, -1.0775e-06, 9.4275e-10, -1.167e-12, 7.5071e-16, -2.3206e-19, 2.8308e-23),
}  # fmt: skip


def rows(d2, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (124.3954, 20.97, 1.492),  # 1
        (-2305.1919, d2, None),
        (136.1761, 14.06, 1.492),
        (95.4612, 16.59, None),
        (-570.5465, 5.89, 1.72315),  # 5
        (107.3514, 0.84986, None),
        (112.0741, 28.0, 1.59142),
        (-247.8398, 0.2, None),
        (112.0741, 28.0, 1.59142),
        (-247.8398, 0.82, None),  # 10
        (4394.541, 9.0, 1.492),
        (1589.99, 7.34591, None),
        (0.0, 37.5, None),
        (-199.2794, 8.23, 1.492),
        (-2366.7481, d15, None),  # 15
        (-73.8501, 4.0, 1.492),
        (-70.0, 7.48, 1.432),
        (0.0, 10.3, 1.539),
        (0.0, d19, None),  # 19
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
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
print(json.dumps(out))
