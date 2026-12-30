"""Lithography lens for 193 nm, NA 0.65, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 78.337  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 3.73623e-08, 1.038222e-12, -3.965564e-16, -5.505777e-21, 3.907528e-24, -2.229541e-28),
    7: (0.0, 4.848022e-09, 4.158133e-12, 1.071518e-16, -9.26675e-21, 7.709364e-25, -4.176635e-29),
    12: (0.0, -1.028517e-07, 1.142371e-11, 1.548505e-15, 3.030974e-19, -8.699782e-24, 1.590852e-26),
    20: (0.0, 2.096099e-08, 3.467669e-13, 2.256954e-18, -4.666722e-23, -1.19079e-27, 8.053524e-32),
    24: (0.0, -3.621224e-09, -5.579396e-13, 7.419379e-18, -3.142413e-22, 7.943315e-27, -9.396981e-32),
    26: (0.0, -2.374654e-08, 3.14142e-13, -2.583907e-18, 8.955907e-23, -8.404456e-27, 7.322317e-32),
    34: (0.0, 6.812835e-08, 5.847001e-12, -1.362069e-17, 8.105142e-20, -1.014027e-23, 8.198208e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 11.0, 1.5602),  # 1
    (291.96, 13.576, None),
    (-2468.391, 18.43, 1.5602),
    (-212.937, 2.174, None),
    (632.275, 36.661, 1.5602),  # 5
    (-195.51, 1.716, None),
    (209.897, 30.803, 1.5602),
    (0.0, 10.964, None),
    (179.37, 11.379, 1.5602),
    (85.411, 36.359, None),  # 10
    (0.0, 9.31, 1.5602),
    (137.526, 70.188, None),
    (-94.815, 9.31, 1.5602),
    (354.874, 22.479, None),
    (-94.483, 10.344, 1.5602),  # 15
    (-819.857, 20.429, None),
    (-1867.588, 33.299, 1.5602),
    (-217.001, 1.0, None),
    (0.0, 40.0, 1.5602),
    (-234.059, 1.0, None),  # 20
    (477.242, 37.938, 1.5602),
    (-515.192, 86.709, None),
    (0.0, 120.402, None),
    (298.27, 48.2, 1.5602),
    (0.0, 11.574, None),  # 25
    (275.687, 36.978, 1.5602),
    (0.0, 10.799, None),
    (203.097, 32.137, 1.5602),
    (533.727, 2.293, None),
    (186.253, 28.417, 1.5602),  # 30
    (1013.907, 5.512, None),
    (1325.581, 18.749, 1.5602),
    (107.474, 22.379, None),
    (180.126, 18.257, 1.5602),
    (0.0, 50.898, None),  # 35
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
