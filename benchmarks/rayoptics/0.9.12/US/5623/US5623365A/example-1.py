"""Lithography lens for 248 nm, 5 times smaller, NA 0.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 31  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 120.0115  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    33: (-1.0, -2.73103e-12, -1.50751e-17, -2.53992e-22, -1.91297e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-161.715, 10.0, 1.508379),  # 1
    (-199.952, 0.1, None),
    (340.968, 10.0, 1.508379),
    (142.471, 11.075, None),
    (354.193, 10.0, 1.508379),  # 5
    (176.097, 12.704, None),
    (1212.997, 18.058, 1.508379),
    (-256.398, 0.1, None),
    (203.59, 20.354, 1.508379),
    (-1353.068, 0.1, None),  # 10
    (175.77, 27.036, 1.508379),
    (-251.16, 0.1, None),
    (1001.806, 10.0, 1.508379),
    (72.058, 23.31, None),
    (-164.443, 10.0, 1.508379),  # 15
    (121.239, 34.141, None),
    (374.728, 10.0, 1.508379),
    (204.012, 37.747, None),
    (178.226, 19.926, 1.508379),
    (-384.487, 0.1, None),  # 20
    (537.059, 11.469, 1.508379),
    (-923.608, 0.1, None),
    (254.543, 10.0, 1.508379),
    (147.932, 23.858, None),
    (-103.925, 10.0, 1.508379),  # 25
    (336.922, 51.251, None),
    (29381.534, 17.922, 1.508379),
    (-291.819, 14.167, None),
    (674.998, 32.585, 1.508379),
    (-203.019, 0.1, None),  # 30
    (0.0, 10.0, 1.508379),
    (0.0, 0.0, None),
    (27904300.0, 0.0, 10001.0),
    (0.0, 0.1, None),
    (439.333, 30.382, 1.508379),  # 35
    (-262.348, 0.1, None),
    (109.366, 30.642, 1.508379),
    (319.908, 7.633, None),
    (186.858, 41.685, 1.508379),
    (56.28, 13.586, None),  # 40
    (124.936, 10.0, 1.508379),
    (72.744, 0.1, None),
    (56.018, 13.034, 1.508379),
    (70.161, 29.956, None),
    (77.762, 10.0, 1.508379),  # 45
    (51.774, 0.313, None),
    (46.306, 20.929, 1.508379),
    (-173.472, 3.236, None),
    (-102.641, 10.0, 1.508379),
    (-308.947, 12.00074, None),  # 50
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
