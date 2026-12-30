"""Lithography lens with a very wide field for 193 nm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 33
EPD = 1.0  # no value depends on it
DISTANCE = 55.977  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -3.9073e-08, 2.7798e-14, 4.48296e-18, 1.42951e-21, -2.00639e-25),
    13: (0.0, -2.34706e-08, -3.09208e-13, -9.17319e-18, -1.959e-22, -1.49005e-26),
    25: (0.0, -4.36112e-08, 3.88626e-12, -1.27775e-16, 3.47307e-21, -8.12555e-26),
    27: (0.0, -3.59877e-08, -4.13098e-12, 2.74168e-17, -5.44566e-21, -3.51659e-25),
    31: (0.0, -7.8188e-09, 6.25582e-13, -7.67116e-18, 2.42844e-22, -5.85103e-27),
    43: (0.0, -4.80511e-09, -4.24626e-15, -7.73379e-18, -1.5671e-22, 7.81612e-27),
    45: (0.0, -1.26619e-08, 1.11075e-12, -3.15462e-18, -2.34952e-22, 1.65e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (236.375, 36.708, 1.560326),  # 1
    (-1326.86, 1.0, None),
    (305.858, 27.807, 1.560326),
    (-4988.92, 1.0, None),
    (478.298, 13.0, 1.560326),  # 5
    (216.036, 3.877, None),
    (246.432, 13.0, 1.560326),
    (142.617, 42.514, None),
    (-176.904, 13.0, 1.560326),
    (212.782, 47.102, None),  # 10
    (-134.266, 13.0, 1.560326),
    (-276.22, 1.0, None),
    (-312.207, 13.0, 1.560326),
    (-305.626, 13.453, None),
    (-3214.32, 61.536, 1.560326),  # 15
    (-190.911, 1.316, None),
    (-837.247, 37.999, 1.560326),
    (-291.832, 27.817, None),
    (266.829, 52.664, 1.560326),
    (11121.12, 1.0, None),  # 20
    (200.702, 52.406, 1.560326),
    (2260.973, 10.96, None),
    (386.778, 13.004, 1.560326),
    (152.011, 41.781, None),
    (-300.824, 13.0, 1.560326),  # 25
    (156.593, 35.07, None),
    (-262.372, 13.046, 1.560326),
    (282.691, 39.674, None),
    (-152.11, 33.875, 1.560326),
    (-205.29, 13.0, None),  # 30
    (-946.981, 39.169, 1.560326),
    (-230.012, 8.0, None),
    (0.0, 8.067, None),
    (-1744.14, 47.891, 1.560326),
    (-245.859, 6.842, None),  # 35
    (445.398, 57.58, 1.560326),
    (-411.974, 13.0, None),
    (-300.0, 27.0, 1.560326),
    (-1310.39, 1.038, None),
    (629.495, 46.394, 1.560326),  # 40
    (-1301.22, 1.133, None),
    (300.0, 41.497, 1.560326),
    (572.761, 1.032, None),
    (197.744, 36.45, 1.560326),
    (546.586, 1.0, None),  # 45
    (283.437, 13.0, 1.560326),
    (108.534, 20.411, None),
    (177.134, 55.444, 1.560326),
    (123.882, 1.0, None),
    (78.959, 67.373, 1.560326),  # 50
    (482.436, 13.094, None),  # 51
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
