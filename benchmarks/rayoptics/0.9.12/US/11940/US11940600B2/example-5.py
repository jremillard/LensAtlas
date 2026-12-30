"""Wide-angle lens, 7 elements, 2.01 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-29.0305, 0.31626, -0.37188, 0.33537, -0.21851, 0.09319, -0.023146, 0.0025117, 0.0, 0.0),
    2: (-8.5105, 0.88226, -1.2743, 1.8833, -2.191, 1.3939, -0.61189, 0.21574, 0.0, 0.0),
    3: (1.7631, 0.18156, -0.52039, 1.3045, -3.0845, 4.4818, -4.812, 2.9133, 0.0, 0.0),
    4: (5.3744, 0.20253, -0.45635, 4.5862, -24.602, 79.314, -139.31, 112.59, 0.0, 0.0),
    6: (3.2914, 0.074618, -0.70211, 10.754, -105.84, 618.69, -2210.2, 4662.8, -5298.5, 2468.2),
    7: (4.2771, -0.40823, 0.10354, 3.5011, -34.432, 154.48, -402.93, 633.84, -560.11, 212.27),
    8: (30.8068, -0.87301, 1.9589, -8.9576, 36.682, -120.17, 274.54, -379.84, 282.48, -86.179),
    9: (-50.7562, -0.70709, 3.1898, -12.893, 34.687, -59.117, 62.107, -36.501, 9.2533, -0.079157),
    10: (-93.7464, -0.34804, 2.9741, -14.488, 42.268, -77.601, 90.728, -65.536, 26.699, -4.7107),
    11: (99.0, -0.011446, 0.92921, -5.7487, 17.724, -32.211, 35.897, -24.223, 9.1477, -1.4958),
    12: (99.0, -0.046715, 0.5582, -3.7376, 12.612, -23.782, 26.602, -17.616, 6.4058, -0.99136),
    13: (-0.2129, -0.37257, 1.7871, -4.782, 8.8995, -10.798, 8.4156, -4.0272, 1.0651, -0.11805),
    14: (-7.7649, -0.38718, 0.45762, -0.58676, 0.58348, -0.41175, 0.17381, -0.034712, 0.0012524, 0.00031313),
    15: (-3.2611, -0.22741, 0.22745, -0.17318, 0.092626, -0.034219, 0.0084998, -0.0013485, 0.00012291, -4.8815e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.1463, 0.3379, 1.54),  # 1
    (10.0418, 0.2611, None),
    (1.7214, 0.3624, 1.64),
    (2.5396, 0.2015, None),
    (0.0, 0.026, None),  # 5
    (2.8664, 0.687, 1.55),
    (-2.1901, 0.0831, None),
    (-9.885, 0.24, 1.67),
    (3.4721, 0.024, None),
    (8.4208, 0.2977, 1.55),  # 10
    (-25.0, 0.024, None),
    (1046.212, 0.6122, 1.55),
    (-1.4034, 0.2029, None),
    (1.0331, 0.4345, 1.54),
    (0.6594, 0.5306, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.5212, None),  # 17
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
radius, thickness, index = ROWS[0]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)], first=1))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
