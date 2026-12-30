"""Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 18
EPD = 1.0  # no value depends on it
DISTANCE = 159.91  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 5.655433e-09, -9.761116e-13, -5.760406e-17, -8.900881e-21, 6.01889e-25, 1.2266e-28, -4.790467e-33),
    2: (0.0, -6.971343e-08, 1.596973e-12, -1.156489e-16, -6.146567e-21, 3.857142e-25, 1.130926e-28, -3.918967e-33),
    8: (2.062997, 3.046348e-07, -2.473855e-11, -1.369273e-15, -2.096578e-18, 5.848018e-22, -2.847819e-25, -6.295862e-31),
    9: (0.0, -1.273407e-07, -5.39202e-11, 2.383841e-14, -4.688497e-18, -3.461126e-22, -1.331753e-25, 9.443424e-30),
    10: (-5.185475, -1.153426e-07, -6.068909e-11, 2.95814e-14, -4.936248e-18, -1.811705e-22, -9.26087e-26, 5.901073e-29),
    16: (0.1483773, 1.529142e-08, 2.653064e-13, -1.610087e-18, 1.839705e-22, -2.145983e-26, 1.090597e-30, -2.080577e-35),
    21: (0.05505534, -1.395115e-08, -3.478119e-13, -9.176869e-18, 7.786648e-23, -1.742447e-26, 6.151744e-31, -1.381606e-35),
    27: (0.0, -2.915211e-08, 4.0969e-12, 1.642705e-16, -1.898429e-20, -9.051554e-26, 1.7446e-28, -1.0468521e-32),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1426.235, 13.395, 1.5602),  # 1
    (-18646.845, 1.0, None),
    (234.396, 26.952, 1.5602),
    (-1043.49, 1.0, None),
    (132.015, 29.134, 1.5602),  # 5
    (695.945, 36.199, None),
    (-2151.684, 8.0, 1.5602),
    (119.308, 40.946, None),
    (0.0, 10.001, 1.5602),
    (139.306, 32.296, None),  # 10
    (-64.778, 7.5, 1.5602),
    (358.861, 59.331, None),
    (1808.193, 43.533, 1.5602),
    (-190.795, 1.0, None),
    (-12637.113, 27.113, 1.5602),  # 15
    (-309.272, 2.989, None),
    (329.502, 39.999, 1.5602),
    (361.11, 99.711, None),
    (422.259, 45.89, 1.5602),
    (-1020.802, 95.132, None),  # 20
    (213.405, 42.491, 1.5602),
    (22708.67, 1.0, None),
    (152.762, 43.718, 1.5602),
    (713.753, 23.81, None),
    (-1740.329, 10.0, 1.5602),  # 25
    (272.427, 1.0, None),
    (214.892, 33.772, 1.5602),
    (1651.406, 63.178, None),  # 28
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
