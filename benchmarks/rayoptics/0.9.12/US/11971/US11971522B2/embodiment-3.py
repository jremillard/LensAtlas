"""Miniature camera lens, 6 elements, 6.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.4677, -0.0066986, -0.02529, 0.082769, -0.16818, 0.20896, -0.16355, 0.078833, -0.021431, 0.0025205),
    3: (-99.0, -0.0063042, 0.031756, -0.085286, 0.12199, -0.11439, 0.073554, -0.03062, 0.0071133, -0.0006471),
    4: (-20.3839, -0.097117, 0.21923, -0.57536, 1.0044, -1.2161, 1.0223, -0.56425, 0.18116, -0.025309),
    5: (-3.891, -0.04437, 0.35605, -1.3066, 3.1039, -5.1406, 5.7191, -3.9902, 1.5589, -0.25833),
    6: (-2.3329, -0.020935, 0.17334, -0.7147, 1.9935, -3.7639, 4.545, -3.3178, 1.3265, -0.22217),
    7: (-52.295, 0.00021389, -0.037098, 0.0033441, 0.075947, -0.19638, 0.2674, -0.2133, 0.093102, -0.017139),
    8: (5.9964, 0.28154, -1.1295, 2.2975, -3.0167, 1.2889, 1.9937, -3.3952, 2.0594, -0.4675),
    9: (-18.6165, 0.59088, -2.4013, 5.8994, -9.8106, 10.813, -7.7821, 3.5269, -0.91371, 0.10294),
    10: (-99.0, 0.31769, -1.3344, 2.6511, -3.3105, 2.5262, -1.1027, 0.22536, -0.0026145, -0.0041749),
    11: (-89.6703, -0.094332, -0.045138, -0.17765, 0.8361, -1.3739, 1.2005, -0.59313, 0.15612, -0.017),
    12: (-5.5553, -0.30859, 0.66574, -0.85328, 0.8668, -0.66078, 0.34181, -0.10997, 0.019699, -0.0015007),
    13: (-83.6612, -0.24415, 0.45418, -0.51055, 0.37065, -0.17514, 0.050009, -0.0070094, 0.00013583, 4.506e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1, None),  # 1
    (2.1229, 0.7174, 1.53),
    (-471.1521, 0.2063, None),
    (3.0232, 0.2, 1.61),
    (1.2732, 0.1168, None),  # 5
    (2.0184, 0.9046, 1.53),
    (5.282, 1.2799, None),
    (-3.1891, 0.2, 1.53),
    (-3.2783, 0.1353, None),
    (5.8282, 0.3, 1.61),  # 10
    (16.9852, 0.1479, None),
    (-4.5222, 0.2, 1.53),
    (11.2153, 0.4669, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.9148, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
print(json.dumps(out))
