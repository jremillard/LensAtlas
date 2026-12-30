"""Lithography lens for 157 nm with four mirrors, 5 times smaller, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 61.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 1.81313e-08, 1.45718e-13, -1.78341e-18, 2.65148e-22),
    15: (0.0, -5.88707e-08, -8.44226e-13, -7.43823e-17, -1.97114e-22),
    22: (0.0, -2.94829e-08, 3.84432e-12, -3.93756e-17, -3.45603e-22),
    30: (0.0, 1.00809e-07, 6.69526e-13, -6.09327e-18, 8.30042e-22),
    36: (0.0, -1.3785e-07, -5.08803e-12, -2.72924e-16, -2.02953e-20),
    39: (0.0, -1.1153e-07, 6.50079e-12, 1.5756e-16, -1.72336e-20),
    43: (0.0, 1.70111e-07, -2.58296e-12, 6.08232e-16, 2.3216e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (211.2708, 26.106514, 1.56),  # 1
    (459.51275, 321.906829, None),
    (-213.95008, 20.0, 1.56),
    (-1566.75457, 16.80282, None),
    (-284.67128, -16.80282, "mirror"),  # 5
    (-1566.75457, -20.0, 1.56),
    (-213.95008, -291.906829, None),
    (1086.35493, 358.70965, "mirror"),
    (318.29494, 44.86014, 1.56),
    (-887.18127, 1.0, None),  # 10
    (171.70178, 32.360508, 1.56),
    (289.7117, 292.761556, None),
    (-1680.12168, -262.761555, "mirror"),
    (417.88785, 346.788846, "mirror"),
    (-280.2777, 23.0, 1.56),  # 15
    (-181.49299, 1.0, None),
    (362.82014, 70.0, 1.56),
    (-416.73075, 146.098155, None),
    (-156.85191, 20.0, 1.56),
    (267.60016, 1.0, None),  # 20
    (187.76395, 25.225435, 1.56),
    (384.80207, 2.961318, None),
    (431.01527, 41.508704, 1.56),
    (-276.05667, 1.0, None),
    (308.47916, 20.0, 1.56),  # 25
    (136.0101, 20.206121, None),
    (277.79256, 21.0, 1.56),
    (333.4988, 1.0, None),
    (125.2788, 25.793541, 1.56),
    (216.27362, 7.601524, None),  # 30
    (154.24702, 48.496542, 1.56),
    (-544.19222, 18.72223, None),
    (-285.23875, 20.0, 1.56),
    (-800.5158, 10.0, None),
    (0.0, 13.059929, None),  # 35
    (-322.7488, 16.0, 1.56),
    (-286.86928, 1.0, None),
    (164.94509, 45.299315, 1.56),
    (-210.06061, 2.81882, None),
    (-163.13416, 15.0, 1.56),  # 40
    (-369.63693, 1.0, None),
    (111.12796, 27.284262, 1.56),
    (1842.35594, 1.0, None),
    (92.2288, 20.0, 1.56),
    (177.36266, 1.236998, None),  # 45
    (177.43094, 16.861444, 1.56),
    (186.23389, 1.0, None),
    (165.56422, 15.0, 1.56),
    (-1131.06283, 6.0, None),  # 49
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
