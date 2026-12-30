"""Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 21
EPD = 1.0  # no value depends on it
DISTANCE = 106.385  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 2.528207e-08, 4.96235e-13, 3.071542e-17, 3.550497e-21, -1.267417e-24, 2.105416e-28, -9.135087e-33),
    6: (0.0, -2.819139e-08, -9.031712e-12, -5.50938e-16, -4.368963e-19, 1.610697e-22, -6.691954e-26, 1.018697e-29),
    8: (-0.6736209, 3.050101e-08, 4.26254e-12, -8.45676e-17, -9.973877e-21, 2.488445e-23, -6.291342e-27, 2.742974e-31),
    10: (0.0, -5.618244e-09, 1.626901e-13, -7.890662e-18, -8.409742e-23, 5.4059e-27, -1.183796e-30, 9.723656e-35),
    18: (0.0, 2.731662e-08, -4.745926e-12, -4.360318e-16, 2.047793e-20, -2.603323e-23, 4.124923e-27, -4.240206e-31),
    23: (0.0, 1.506776e-08, 2.875274e-14, 9.782798e-18, -1.279117e-22, 1.352392e-26, -5.887927e-31, -1.075106e-35),
    26: (0.0, -9.390134e-09, -1.137122e-12, 1.260621e-17, -8.405644e-22, 3.51704e-26, -1.261846e-30, 1.403193e-35),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 18.041, 1.5602),  # 1
    (-247.429, 1.0, None),
    (239.985, 22.003, 1.5602),
    (0.0, 68.685, None),
    (0.0, 10.923, 1.5602),  # 5
    (120.0, 27.648, None),
    (-108.637, 10.923, 1.5602),
    (214.504, 71.415, None),
    (0.0, 35.572, 1.5602),
    (-224.08, 1.0, None),  # 10
    (1433.942, 38.955, 1.5602),
    (-280.0, 1.0, None),
    (519.014, 36.927, 1.5602),
    (-450.0, 1.0, None),
    (138.532, 33.304, 1.5602),  # 15
    (294.953, 39.798, None),
    (0.0, 10.923, 1.5602),
    (105.077, 38.26, None),
    (-170.288, 10.923, 1.5602),
    (148.736, 65.4, None),  # 20
    (0.0, 23.213, None),
    (0.0, 29.628, 1.5602),
    (-237.93, 1.0, None),
    (313.49, 47.271, 1.5602),
    (-503.041, 64.62, None),  # 25
    (287.758, 27.098, 1.5602),
    (0.0, 4.702, None),
    (269.078, 38.857, 1.5602),
    (-669.791, 1.0, None),
    (129.185, 33.484, 1.5602),  # 30
    (155.969, 79.042, None),  # 31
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
