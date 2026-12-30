"""Lithography lens for 193 nm, NA 0.725. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 40
EPD = 1.0  # no value depends on it
DISTANCE = 55.106  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    48: (0.0, 1.093201e-08, -9.763422e-13, 1.292451e-17, -6.387609e-22),
    56: (0.0, 7.093201e-08, 8.638494e-12, -6.726737e-14, 2.510662e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-111.14, 12.0, 1.5603),  # 1
    (-102.11, 3.47, None),
    (-99.94, 8.0, 1.5603),
    (775.47, 19.1, None),
    (-1169.68, 26.61, 1.5603),  # 5
    (-190.31, 0.75, None),
    (-7538.92, 28.78, 1.5603),
    (-242.35, 0.75, None),
    (453.73, 31.84, 1.5603),
    (-497.77, 0.75, None),  # 10
    (225.79, 34.83, 1.5603),
    (-2018.96, 0.75, None),
    (160.01, 41.42, 1.5603),
    (90.15, 37.29, None),
    (-351.08, 9.0, 1.5603),  # 15
    (107.55, 35.72, None),
    (-141.02, 9.0, 1.5603),
    (490.2, 12.18, None),
    (1155.98, 22.67, 1.5603),
    (-209.81, 0.75, None),  # 20
    (551.99, 21.87, 1.5603),
    (-373.78, 0.75, None),
    (330.61, 22.98, 1.5603),
    (-647.96, 0.75, None),
    (305.08, 23.38, 1.5603),  # 25
    (-551.5, 0.75, None),
    (347.08, 29.51, 1.5603),
    (101.2, 36.61, None),
    (-144.92, 9.0, 1.5603),
    (155.79, 36.69, None),  # 30
    (-108.51, 10.0, 1.5603),
    (-1179.35, 3.68, None),
    (-662.63, 26.99, 1.5014),
    (-144.04, 0.75, None),
    (456.34, 34.51, 1.5014),  # 35
    (-318.08, 0.75, None),
    (416.57, 40.87, 1.5014),
    (-292.52, 18.08, None),
    (-242.77, 13.0, 1.5603),
    (-524.81, 0.75, None),  # 40
    (385.18, 13.0, 1.5603),
    (220.24, 13.94, None),
    (364.81, 35.85, 1.5014),
    (-480.53, 52.96, None),
    (219.93, 30.56, 1.5603),  # 45
    (1283.35, 0.75, None),
    (155.63, 36.96, 1.5603),
    (879.47, 15.64, None),
    (-545.45, 11.0, 1.5603),
    (-3729.69, 0.75, None),  # 50
    (128.68, 79.53, 1.5603),
    (47.35, 0.75, None),
    (43.6, 12.98, 1.5014),
    (102.23, 0.75, None),
    (84.41, 5.89, 1.5014),  # 55
    (181.53, 3.04, None),
    (0.0, 2.0, 1.5014),
    (0.0, 12.0, None),  # 58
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
