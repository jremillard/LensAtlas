"""Lithography lens for 193 nm, NA 0.65, example 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 29
EPD = 1.0  # no value depends on it
DISTANCE = 59.534  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 3.441391e-08, -2.616189e-12, 9.175226e-17, -2.861419e-20, 8.10447e-24, -7.296145e-28),
    6: (0.0, -7.554035e-08, -8.11344e-12, 4.32058e-15, 6.0999e-19, -1.472017e-22, 2.367379e-26),
    8: (0.0, -1.174998e-07, 1.010874e-11, -5.601546e-15, -5.325149e-19, 1.095341e-22, -7.413466e-27),
    10: (0.0, -7.107743e-08, -5.995307e-12, -3.259545e-16, 3.02966e-21, -4.964934e-24, 2.870385e-28),
    17: (0.0, -6.901972e-08, -6.690174e-12, -3.236268e-16, 7.966691e-20, -2.373952e-23, 5.464713e-27),
    23: (0.0, 3.462617e-10, 2.376572e-13, 1.798095e-18, 4.781755e-22, -1.877552e-26, 1.18918e-30),
    31: (0.0, 1.055515e-09, -3.651336e-14, -1.317019e-18, 7.398814e-23, -1.02599e-26, 6.116071e-31),
    38: (0.0, 7.064793e-09, -9.877785e-12, -4.240566e-17, -3.792715e-20, -1.452718e-24, 1.117639e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 16.6, 1.5602),  # 1
    (-202.38, 0.8, None),
    (280.147, 18.709, 1.5602),
    (-445.924, 22.855, None),
    (0.0, 18.941, 1.5602),  # 5
    (107.558, 15.137, None),
    (0.0, 11.0, 1.5602),
    (106.669, 39.484, None),
    (0.0, 22.061, 1.5602),
    (-180.483, 0.8, None),  # 10
    (187.38, 24.573, 1.5602),
    (-623.254, 10.0, None),
    (140.566, 23.964, 1.5602),
    (107.526, 29.179, None),
    (-151.972, 11.0, 1.5602),  # 15
    (171.516, 30.143, None),
    (-112.343, 11.0, 1.5602),
    (0.0, 30.281, None),
    (-435.825, 46.381, 1.5602),
    (-127.0, 0.8, None),  # 20
    (325.622, 46.741, 1.5602),
    (-410.69, 0.8, None),
    (187.578, 45.209, 1.5602),
    (0.0, 46.773, None),
    (-482.595, 11.0, 1.5602),  # 25
    (157.836, 41.196, None),
    (-175.762, 11.0, 1.5602),
    (253.867, 15.534, None),
    (0.0, 31.669, None),
    (0.0, 40.31, 1.5602),  # 30
    (-213.855, 1.457, None),
    (794.896, 33.225, 1.5602),
    (-385.054, 0.8, None),
    (308.035, 38.589, 1.5602),
    (-847.571, 0.8, None),  # 35
    (145.851, 47.0, 1.5602),
    (284.015, 70.097, None),
    (232.327, 44.283, 1.5602),
    (0.0, 30.275, None),  # 39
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
