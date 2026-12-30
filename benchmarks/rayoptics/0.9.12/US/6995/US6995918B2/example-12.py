"""Lithography lens with two mirrors on one axis for 157 nm, 4 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.0  # nm
STOP = 25
EPD = 1.0  # no value depends on it
DISTANCE = 63.346  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.255133e-08, 1.395979e-13, -1.009633e-16, 4.472929e-21, 1.933908e-24, -3.573554e-28),
    3: (0.0, 1.715982e-08, 1.867849e-13, 1.91857e-17, -5.826782e-20, 9.440074e-24, 1.973849e-28),
    5: (0.8550872, 1.081079e-08, 1.551602e-13, 7.022939e-18, -6.098034e-21, 4.929424e-25, 1.438389e-29),
    7: (0.0, 1.715982e-08, 1.867849e-13, 1.91857e-17, -5.826782e-20, 9.440074e-24, 1.973849e-28),
    8: (0.0, 3.098651e-09, 2.787833e-13, -1.677261e-16, 1.684901e-20, -7.086691e-25, 6.530829e-30),
    10: (0.9872928, 1.142429e-09, 4.039291e-13, -8.905924e-17, 4.728326e-21, 2.776075e-25, -3.188109e-29),
    12: (0.0, 3.098651e-09, 2.787833e-13, -1.677261e-16, 1.684901e-20, -7.086691e-25, 6.530829e-30),
    14: (0.0, -8.058628e-09, 5.469068e-13, -1.863316e-17, 4.646973e-22, -6.797904e-27, 4.401325e-32),
    15: (0.0, 8.819915e-10, 1.397684e-13, -9.400188e-19, 0.0, 1.176176e-27, 0.0),
    17: (0.0, -1.822365e-08, 3.451273e-13, -2.486759e-17, 4.418373e-22, -5.160404e-27, -1.986704e-31),
    20: (0.0, 3.055326e-08, 4.87376e-12, 2.383916e-16, -6.806035e-21, 7.977247e-24, -8.335599e-28),
    21: (0.0, -1.728562e-07, 1.235438e-11, 8.006503e-16, -6.090344e-20, -4.00498e-24, -5.89495e-28),
    24: (0.0, 3.819315e-08, 6.635548e-12, -2.544128e-16, 3.425391e-20, -2.492308e-24, 4.150762e-29),
    26: (0.0, 5.160883e-09, -9.68787e-13, -5.829555e-16, 5.807106e-20, -3.45819e-24, 9.835304e-29),
    29: (0.0, -8.273895e-09, 2.604783e-11, -4.590743e-15, 2.375151e-18, -7.369796e-22, 6.477749e-26),
    30: (0.0, -1.430127e-07, -8.553894e-12, -7.23577e-15, 4.163768e-18, -2.463212e-21, 2.053279e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (973.794, 19.006, 1.56),  # 1
    (-274.73, 408.564, None),
    (-117.937, 15.0, 1.56),
    (-21944.448, 22.129, None),
    (-183.531, -22.129, "mirror"),  # 5
    (-21944.448, -15.0, 1.56),
    (-117.937, -391.508, None),
    (-2342.325, -16.507, 1.56),
    (447.067, -0.506, None),
    (-376.377, 0.506, "mirror"),  # 10
    (447.067, 16.507, 1.56),
    (-2342.325, 373.416, None),
    (1097.08, 47.121, 1.56),
    (-515.51, 27.362, None),
    (280.43, 47.913, 1.56),  # 15
    (718.618, 7.108, None),
    (198.349, 27.611, 1.56),
    (249.428, 300.922, None),
    (-216.473, 10.0, 1.56),
    (445.322, 181.217, None),  # 20
    (-171.59, 10.0, 1.56),
    (666.307, 32.257, None),
    (625.617, 30.422, 1.56),
    (-151.533, 8.809, None),
    (0.0, 47.28, None),  # 25
    (180.626, 36.149, 1.56),
    (-335.594, 9.318, None),
    (100.005, 44.237, 1.56),
    (88.936, 17.909, None),
    (70.805, 41.541, 1.56),  # 30
    (-1049.267, 30.0, None),  # 31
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
