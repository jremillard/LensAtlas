"""Projection lens for a rear projection monitor, 127.3 mm F/6, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 585.975  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 5.5542e-07, -1.4135e-10, 2.4172e-14, 1.2234e-18, -1.35e-21, 1.7631e-25),
    2: (-0.039547, 1.8005e-07, -3.3979e-10, 1.4978e-13, -7.8169e-17, -3.9974e-21, 1.6767e-24),
    3: (0.0, 5.5992e-09, -4.3909e-13, -2.8727e-14, -1.8376e-19, 3.7384e-21, -2.2208e-25),
    4: (0.0, 9.9934e-07, -7.5851e-11, 4.9858e-14, 1.7606e-16, -9.055e-20, 1.5339e-23),
    11: (0.0, -1.3055e-06, -1.0674e-09, 1.0318e-14, -3.1229e-19, -6.1009e-20, 1.0654e-22),
    12: (-0.72657, -1.1167e-06, -1.2571e-10, -2.9238e-13, 9.29e-17, 9.8782e-20, -1.18e-23),
    14: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (185.1534, 7.0, 1.49378),  # 1
    (55.9573, 37.12445, None),
    (-311.4152, 6.0, 1.59495),
    (616.7119, 48.27261, None),
    (0.0, 1.0, None),  # 5
    (88.7846, 13.374, 1.72793),
    (-166.1071, 25.22543, None),
    (-237.5918, 3.715, 1.81264),
    (70.5708, 22.29, 1.48915),
    (-82.3089, 10.402, None),  # 10
    (-51.6791, 8.916, 1.49378),
    (-55.5693, 166.1314, None),
    (0.0, 4.458, 1.49378),
    (-148.6, 9.92784, None),  # 14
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
out["element_3"] = 1 / focal_length(build(ROWS[5:7], first=6))
out["element_4"] = 1 / focal_length(build(ROWS[7:9], first=8))
out["element_5"] = 1 / focal_length(build(ROWS[8:10], front=1.81264, first=9))
out["element_6"] = 1 / focal_length(build(ROWS[10:12], first=11))
out["element_7"] = 1 / focal_length(build(ROWS[12:14], first=13))
print(json.dumps(out))
