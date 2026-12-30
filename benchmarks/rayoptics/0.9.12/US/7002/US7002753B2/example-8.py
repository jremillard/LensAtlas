"""Projection lens for a rear projection monitor, 84.64 mm F/4.56, example 8. RayOptics 0.9.12.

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
    1: (0.0, 1.3663e-06, -7.2971e-10, 3.4739e-13, 6.4405e-18, -1.0543e-19, 3.8994e-23),
    2: (-0.039547, 6.2351e-08, -1.7631e-09, 2.0457e-12, -2.7025e-15, -2.544e-19, 3.0154e-22),
    3: (0.0, -1.7792e-08, -2.8884e-10, -3.9648e-13, 3.0951e-16, 7.2473e-19, -3.6214e-22),
    4: (0.0, 2.0068e-06, -2.8238e-10, -4.4828e-13, 5.6264e-15, -7.0143e-18, 3.8836e-21),
    11: (0.0, -3.9433e-06, -4.3889e-09, 4.3142e-12, 6.7264e-15, 9.2526e-18, 7.5354e-21),
    12: (-0.72657, -2.8029e-06, -9.1027e-10, -4.34e-12, 3.2915e-15, 1.1406e-17, 1.2606e-20),
    14: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (105.2922, 5.5, 1.49378),  # 1
    (37.5621, 26.71513, None),
    (-91.1548, 4.5, 1.59495),
    (815.625, 25.11702, None),
    (71.1566, 10.0, 1.75453),  # 5
    (-141.9667, 9.1951, None),
    (0.0, 13.33371, None),
    (5825.678, 12.0, 1.52033),
    (-35.4927, 2.5, 1.81264),
    (-343.9931, 4.99551, None),  # 10
    (-57.7633, 8.0, 1.49378),
    (-31.8511, 120.0577, None),
    (0.0, 3.0, 1.49378),
    (-100.0, 5.00407, None),  # 14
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
out["element_5"] = 1 / focal_length(build(ROWS[8:10], front=1.52033, first=9))
out["element_6"] = 1 / focal_length(build(ROWS[10:12], first=11))
out["element_7"] = 1 / focal_length(build(ROWS[12:14], first=13))
print(json.dumps(out))
