"""Lithography lens for 248 nm, 5 times smaller, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 25  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 120.0165  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    27: (-1.0, -1.227e-11, -4.93739e-16, 4.35829e-21, 1.22769e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-7183.426, 12.036, 1.508379),  # 1
    (-277.966, 0.1, None),
    (1753.436, 10.0, 1.508379),
    (133.116, 20.892, None),
    (-129.156, 10.0, 1.508379),  # 5
    (246.617, 51.556, None),
    (1186.05, 26.334, 1.508379),
    (-180.123, 0.1, None),
    (281.287, 27.319, 1.508379),
    (-367.991, 0.1, None),  # 10
    (171.041, 26.232, 1.508379),
    (-1814.658, 0.1, None),
    (83.495, 10.0, 1.508379),
    (68.446, 31.84, None),
    (-400.118, 10.0, 1.508379),  # 15
    (78.082, 18.004, None),
    (-14254.367, 10.0, 1.508379),
    (227.084, 11.187, None),
    (142.747, 25.105, 1.508379),
    (-220.789, 0.1, None),  # 20
    (-17980.404, 12.758, 1.508379),
    (-253.596, 11.366, None),
    (-2838.911, 10.0, 1.508379),
    (155.055, 8.134, None),
    (0.0, 10.0, 1.508379),  # 25
    (0.0, 0.0, None),
    (15417700.0, 0.0, 10001.0),
    (0.0, 8.135, None),
    (-153.87, 10.0, 1.508379),
    (187.267, 44.249, None),  # 30
    (-477.781, 46.399, 1.508379),
    (-200.35, 1.458, None),
    (-1841.575, 32.478, 1.508379),
    (-136.949, 0.1, None),
    (219.727, 26.348, 1.508379),  # 35
    (-1006.903, 0.1, None),
    (94.856, 28.649, 1.508379),
    (189.397, 0.1, None),
    (106.287, 26.252, 1.508379),
    (52.251, 6.996, None),  # 40
    (60.567, 10.0, 1.508379),
    (50.025, 0.1, None),
    (46.763, 14.474, 1.508379),
    (49.969, 17.818, None),
    (59.808, 10.0, 1.508379),  # 45
    (38.583, 0.1, None),
    (35.807, 20.164, 1.508379),
    (956.425, 2.817, None),
    (-141.699, 8.0, 1.508379),
    (-377.416, 12.00038, None),  # 50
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
