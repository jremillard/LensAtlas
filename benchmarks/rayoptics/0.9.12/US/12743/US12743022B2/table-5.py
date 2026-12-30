"""Lithography lens for the i-line, 1:1, large field, design N344a. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.5  # nm
STOP = 17
EPD = 1.0  # no value depends on it
DISTANCE = 66.365  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.865767e-08, -1.676923e-11, -1.780786e-16, 1.7918e-19, -2.730495e-23, 1.396583e-27),
    4: (0.0, 1.477249e-07, -3.7935e-11, 1.545914e-15, 9.815092e-20, -1.12048e-23, 2.974752e-28),
    6: (0.0, -2.970278e-07, 4.747555e-11, -4.137536e-15, 3.652948e-19, -2.909069e-23, 1.237502e-27),
    7: (0.0, -4.029114e-07, 4.815137e-11, 2.983414e-15, -1.759165e-18, 2.561074e-22, -1.281065e-26),
    9: (0.0, 1.507906e-07, -1.584248e-11, 8.832833e-16, 5.232436e-20, -9.661947e-24, 7.970738e-28),
    13: (0.0, 2.119515e-08, -3.529856e-13, 3.632528e-16, -4.860291e-20, 2.514316e-24, -4.97508e-29),
    16: (0.0, 3.831308e-08, 1.19422e-12, 3.596652e-17, 1.645053e-21, -7.774899e-26, 2.819935e-30),
    18: (0.0, -3.831308e-08, -1.19422e-12, -3.596652e-17, -1.645053e-21, 7.774899e-26, -2.819935e-30),
    21: (0.0, -2.119515e-08, 3.529856e-13, -3.632528e-16, 4.860291e-20, -2.514316e-24, 4.97508e-29),
    25: (0.0, -1.507906e-07, 1.584248e-11, -8.832833e-16, -5.232436e-20, 9.661947e-24, -7.970738e-28),
    27: (0.0, 4.029114e-07, -4.815137e-11, -2.983414e-15, 1.759165e-18, -2.561074e-22, 1.281065e-26),
    28: (0.0, 2.970278e-07, -4.747555e-11, 4.137536e-15, -3.652948e-19, 2.909069e-23, -1.237502e-27),
    30: (0.0, -1.477249e-07, 3.7935e-11, -1.545914e-15, -9.815092e-20, 1.12048e-23, -2.974752e-28),
    33: (0.0, 3.865767e-08, 1.676923e-11, 1.780786e-16, -1.7918e-19, 2.730495e-23, -1.396583e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-199.533, 15.802, 1.474477),  # 1
    (-126.741, 1.533, None),
    (848.271, 36.096, 1.474477),
    (-367.658, 19.01, None),
    (407.5, 21.07, 1.474477),  # 5
    (4053.676, 85.043, None),
    (-187.8, 18.098, 1.474477),
    (123.553, 64.319, None),
    (356.148, 11.492, 1.474477),
    (463.241, 39.181, None),  # 10
    (-108.121, 7.128, 1.619068),
    (1824.505, 1.404, None),
    (1376.122, 44.363, 1.474477),
    (-157.381, 4.552, None),
    (443.299, 56.019, 1.474477),  # 15
    (-163.323, 0.498, None),
    (0.0, 0.498, None),
    (163.323, 56.019, 1.474477),
    (-443.299, 4.552, None),
    (157.381, 44.363, 1.474477),  # 20
    (-1376.122, 1.404, None),
    (-1824.505, 7.128, 1.619068),
    (108.121, 39.181, None),
    (-463.241, 11.492, 1.474477),
    (-356.148, 64.319, None),  # 25
    (-123.553, 18.098, 1.474477),
    (187.8, 85.043, None),
    (-4053.676, 21.07, 1.474477),
    (-407.5, 19.01, None),
    (367.658, 36.096, 1.474477),  # 30
    (-848.271, 1.533, None),
    (126.741, 15.802, 1.474477),
    (199.533, 66.365, None),  # 33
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
