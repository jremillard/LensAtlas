"""Lithography lens for 248 nm, 5 times smaller, NA 0.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 25  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 120.0038  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    27: (-1.0, -5.11751e-12, 8.54374e-17, -1.44876e-21, -2.04374e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-158.037, 10.0, 1.508379),  # 1
    (-195.978, 0.1, None),
    (418.017, 10.0, 1.508379),
    (150.691, 10.66, None),
    (593.972, 10.0, 1.508379),  # 5
    (184.051, 18.792, None),
    (1355.015, 15.227, 1.508379),
    (-312.234, 0.1, None),
    (283.224, 14.666, 1.508379),
    (-26521.348, 0.1, None),  # 10
    (193.354, 26.735, 1.508379),
    (-226.777, 0.1, None),
    (227.211, 17.701, 1.508379),
    (82.978, 19.646, None),
    (-206.1, 33.573, 1.508379),  # 15
    (97.028, 15.098, None),
    (-176.795, 10.0, 1.508379),
    (-444.638, 36.711, None),
    (986.849, 15.336, 1.508379),
    (-202.844, 12.149, None),  # 20
    (94.405, 14.535, 1.508379),
    (90.169, 33.58, None),
    (-86.788, 19.011, 1.508379),
    (-313.565, 36.723, None),
    (0.0, 10.0, 1.508379),  # 25
    (0.0, 0.0, None),
    (25264000.0, 0.0, 10001.0),
    (0.0, 4.489, None),
    (-2416.732, 22.039, 1.508379),
    (-213.149, 3.841, None),  # 30
    (2712.715, 33.65, 1.508379),
    (-166.291, 0.1, None),
    (265.058, 25.092, 1.508379),
    (-898.699, 2.169, None),
    (131.586, 25.03, 1.508379),  # 35
    (456.448, 4.724, None),
    (135.521, 30.512, 1.508379),
    (60.945, 15.469, None),
    (153.381, 10.0, 1.508379),
    (83.658, 0.1, None),  # 40
    (59.07, 12.582, 1.508379),
    (69.362, 40.454, None),
    (88.193, 12.159, 1.508379),
    (53.372, 0.109, None),
    (46.865, 21.483, 1.508379),  # 45
    (-214.592, 3.453, None),
    (-110.371, 10.0, 1.508379),
    (-372.046, 11.99951, None),  # 48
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
out["na_image"] = None  # this program cannot calculate it
out["track"] = None  # this program cannot calculate it
print(json.dumps(out))
