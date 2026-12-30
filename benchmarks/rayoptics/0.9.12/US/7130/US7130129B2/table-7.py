"""Relay lens for a lithography mask, 248 nm, table 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.3  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 44.12  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (1.1741, 3.9084e-08, 3.863e-13, 6.5586e-17, -3.3899e-21, 1.2432e-25),
    12: (0.2501, -2.187e-08, 5.4913e-14, -7.7358e-17, 4.1956e-21, -1.2014e-25),
    17: (-0.2356, -3.4023e-08, -1.0405e-12, 7.3414e-17, -9.7841e-21, 3.0608e-25),
    22: (0.8321, 1.435e-07, -4.9565e-12, 5.753e-16, -3.6123e-20, 1.5494e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-42.28, 30.35, 1.508379),  # 1
    (-78.14, 0.9, None),
    (-338.66, 37.3, 1.508379),
    (-124.59, 0.86, None),
    (2979.91, 45.5, 1.508379),  # 5
    (-219.18, 1.65, None),
    (5302.65, 40.0, 1.508379),
    (-230.16, 156.3, None),
    (-377.28, 26.0, 1.508379),
    (-224.2, 40.6, None),  # 10
    (0.0, 6.0, None),
    (212.83, 39.7, 1.508379),
    (1296.09, 120.3, None),
    (523.3, 11.7, 1.508379),
    (128.28, 148.73, None),  # 15
    (0.0, 113.55, None),
    (146.29, 33.9, 1.508379),
    (345.28, 94.3, None),
    (-268.89, 55.0, 1.508379),
    (-200.89, 0.8, None),  # 20
    (1616.33, 35.5, 1.508379),
    (-174.93, 2.2, None),
    (256.46, 15.9, 1.508379),
    (96.08, 96.71, None),  # 24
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
