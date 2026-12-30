"""Projection lens for a rear projection monitor, 83.41 mm F/4.75, example 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 7
EPD = 1.0  # no value depends on it
DISTANCE = 706.58  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.6914e-06, -8.1946e-10, 3.6405e-13, 2.7667e-17, -1.0762e-19, 3.5704e-23),
    2: (-0.039547, 2.5396e-07, -1.3857e-09, 2.0227e-12, -2.6768e-15, -2.5275e-19, 2.4112e-22),
    3: (0.0, -5.6233e-08, -3.6837e-10, -3.5247e-13, 3.4946e-16, 7.9557e-19, -4.1882e-22),
    4: (0.0, 2.1606e-06, -5.8182e-10, -6.1924e-13, 5.9161e-15, -7.0468e-18, 3.9078e-21),
    8: (0.0, -3.5183e-06, -5.172e-09, 4.2001e-12, 1.8739e-14, 2.6471e-17, 7.4945e-21),
    9: (-0.72657, -2.6671e-06, -1.3137e-09, -2.6658e-12, -1.7201e-15, 4.6175e-17, 2.1987e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (121.3135, 5.5, 1.49378),  # 1
    (37.3704, 26.87716, None),
    (-104.8318, 4.5, 1.59495),
    (-566.5882, 22.1692, None),
    (82.6919, 8.0, 1.71615),  # 5
    (-172.1754, 8.27182, None),
    (0.0, 25.30855, None),
    (-53.8297, 6.0, 1.49378),
    (-31.3113, 1.11, None),
    (-6014.279, 12.0, 1.48915),  # 10
    (-48.209, 2.5, 1.81264),
    (-200.0814, 115.78167, None),  # 12
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["element_1"] = 1 / focal_length(build(ROWS[0:2], first=1))
out["element_2"] = 1 / focal_length(build(ROWS[2:4], first=3))
out["element_3"] = 1 / focal_length(build(ROWS[4:6], first=5))
out["element_4"] = 1 / focal_length(build(ROWS[7:9], first=8))
out["element_5"] = 1 / focal_length(build(ROWS[9:11], first=10))
out["element_6"] = 1 / focal_length(build(ROWS[10:12], front=1.48915, first=11))
print(json.dumps(out))
