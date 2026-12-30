"""Miniature camera lens, 8 elements, 4.433 mm, f/1.679. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0515, 0.0418, -0.082, 0.1925, -0.2543, 0.1923, -0.0752, 0.0071, 0.004, -0.001),
    2: (3.6745, -0.0613, 0.2225, -0.7907, 1.7333, -2.4105, 2.1242, -1.1513, 0.3501, -0.0457),
    3: (-4.7433, -0.1131, 0.4407, -1.7856, 4.822, -8.1035, 8.5172, -5.4431, 1.9346, -0.2931),
    4: (-7.117, -0.038, -0.042, 0.4519, -1.469, 2.9676, -3.7762, 2.9509, -1.2921, 0.2441),
    5: (-10.0, -0.0813, 0.4039, -2.1741, 6.2263, -11.0124, 12.1279, -8.0775, 2.971, -0.461),
    6: (-8.1202, -0.093, 0.2154, -0.8812, 2.0731, -3.2144, 3.1419, -1.8477, 0.5981, -0.0824),
    7: (7.436, -0.2802, 0.6256, -2.2575, 5.23, -7.7298, 7.1778, -4.0296, 1.2473, -0.1635),
    8: (-18.0377, -0.1986, 0.2619, -0.72, 1.3451, -1.6252, 1.2637, -0.6035, 0.1594, -0.0176),
    9: (-27.606, -0.0669, 0.2057, -0.4831, 0.5917, -0.4462, 0.2209, -0.0712, 0.0135, -0.0011),
    10: (-1.2918, 0.1394, -0.224, 0.1863, -0.1077, 0.0497, -0.0161, 0.0032, -0.0003, 0.0),
    11: (-3.6588, 0.1104, -0.2597, 0.2419, -0.1481, 0.0577, -0.0137, 0.0019, -0.0001, 0.0),
    12: (-0.6513, -0.0169, 0.0325, -0.0266, 0.01, -0.002, 0.0002, 0.0, 0.0, 0.0),
    13: (-4.5082, 0.0824, -0.1191, 0.0703, -0.0231, 0.0046, -0.0005, 0.0, 0.0, 0.0),
    14: (-37.6498, 0.2062, -0.3215, 0.2315, -0.0934, 0.0226, -0.0034, 0.0003, 0.0, 0.0),
    15: (-99.0, -0.1155, -0.0315, 0.1041, -0.0604, 0.0174, -0.0029, 0.0003, 0.0, 0.0),
    16: (-1.2552, -0.2449, 0.1488, -0.0586, 0.0151, -0.0026, 0.0003, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.847, 0.754, 1.546),  # 1
    (9.121, 0.162, None),
    (17.599, 0.23, 1.677),
    (4.52, 0.244, None),
    (6.403, 0.455, 1.546),  # 5
    (12.448, 0.173, None),
    (7.478, 0.262, 1.677),
    (7.128, 0.339, None),
    (-6.029, 0.603, 1.546),
    (-1.678, 0.025, None),  # 10
    (-17.836, 0.3, 1.546),
    (-7.708, 0.025, None),
    (-7.022, 0.35, 1.546),
    (-6.991, 0.253, None),
    (-5.625, 0.3, 1.546),  # 15
    (1.917, 0.152, None),
    (0.0, 0.21, 1.518),
    (0.0, 0.64, None),  # 18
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
