"""Projection lens for a rear projection monitor, 163.2 mm F/6, example 13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 6
EPD = 1.0  # no value depends on it
DISTANCE = 706.944  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.5292e-07, -1.0822e-11, 3.1396e-15, 2.6125e-19, -4.4832e-23, 2.6736e-26),
    2: (-0.039547, 1.2381e-08, -1.0729e-10, -4.3022e-15, -7.6653e-18, -2.0628e-21, -2.1674e-25),
    3: (0.0, 3.7175e-08, 3.628e-11, 1.0846e-14, -1.3064e-18, -9.3105e-22, 1.0194e-25),
    4: (0.0, 8.4733e-07, 2.2237e-10, 1.423e-14, 2.0669e-17, -4.0827e-21, 5.9725e-24),
    12: (0.0, -1.7267e-06, -3.2354e-10, -1.0572e-14, 7.7361e-18, 5.4075e-21, -2.6863e-24),
    13: (-0.72657, -1.3451e-06, -1.6095e-10, 3.5545e-15, 1.371e-17, 1.8256e-21, -4.8751e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (176.8559, 6.5, 1.49378),  # 1
    (61.9957, 32.69871, None),
    (-232.7231, 6.5, 1.59495),
    (-1219.194, 65.91736, None),
    (0.0, 0.0, None),  # 5
    (0.0, -4.60426, None),
    (155.9761, 9.0, 1.70557),
    (-122.0741, 34.99076, None),
    (-142.6875, 4.0, 1.81264),
    (141.5064, 17.0, 1.52033),  # 10
    (-99.2354, 39.73209, None),
    (-90.2215, 7.0, 1.49378),
    (-91.3133, 212.5028, None),
    (0.0, 1.8, 1.51872),
    (0.0, -0.00446, None),  # 15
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
out["element_3"] = 1 / focal_length(build(ROWS[6:8], first=7))
out["element_4"] = 1 / focal_length(build(ROWS[8:10], first=9))
out["element_5"] = 1 / focal_length(build(ROWS[9:11], front=1.81264, first=10))
out["element_6"] = 1 / focal_length(build(ROWS[11:13], first=12))
print(json.dumps(out))
