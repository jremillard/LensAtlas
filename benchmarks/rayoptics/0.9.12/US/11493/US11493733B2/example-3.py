"""Miniature camera lens, 8 elements, 3.94 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1217, -0.00983, -0.01129, 0.029854, -0.09622, 0.15717, -0.15458, 0.08957, -0.02863, 0.003889),
    2: (-4.64, -0.05329, -0.07422, 0.3909, -0.86254, 1.1911, -1.0757, 0.60964, -0.19589, 0.027179),
    3: (8.3976, -0.04734, -0.15877, 0.77836, -1.7942, 2.9722, -3.6551, 3.0713, -1.518, 0.32852),
    4: (-6.8942, 0.077867, -0.60779, 1.7871, -4.0117, 7.2456, -9.7821, 8.9275, -4.7282, 1.1182),
    5: (-12.3662, 0.10741, -0.4728, 0.95106, -1.9021, 3.5326, -4.844, 4.1253, -1.6755, 0.17763),
    6: (-4.0787, -0.00758, -0.05554, 0.06228, 0.058783, -1.3897, 5.2047, -8.9619, 7.6423, -2.5773),
    7: (65.9917, -0.10036, 0.10576, -1.106, 4.8606, -13.819, 25.084, -28.126, 17.798, -4.8108),
    8: (75.6579, -0.14324, -0.05054, -0.01982, -0.2615, 0.96197, -1.259, 0.80618, -0.25074, 0.037865),
    9: (-99.0, -0.19902, 0.097771, -0.14257, -1.0199, 4.0232, -6.9557, 6.8194, -3.6879, 0.84487),
    10: (40.5289, -0.20315, 0.2041, 0.050996, -1.3201, 3.3041, -4.2636, 3.1064, -1.2209, 0.20402),
    11: (-99.0, -0.18937, 0.10297, 0.51949, -1.8471, 2.9669, -2.7152, 1.384, -0.35221, 0.03334),
    12: (-49.0594, -0.14795, -0.1987, 1.0957, -2.444, 3.1795, -2.5373, 1.2189, -0.32306, 0.03634),
    13: (36.5754, -0.0094, -0.3024, 0.76101, -1.2239, 1.2462, -0.82248, 0.33864, -0.07896, 0.008052),
    14: (-12.6928, -0.01416, 0.014375, -0.05911, 0.13436, -0.14564, 0.083993, -0.0267, 0.004436, -0.0003),
    15: (-1.2303, -0.24979, 0.16409, -0.0781, 0.048501, -0.02221, 0.00586, -0.00085, 6.03e-05, -1.5e-06),
    16: (-11.5549, -0.15879, 0.12541, -0.07614, 0.033901, -0.01081, 0.002358, -0.00033, 2.69e-05, -9.6e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8679, 0.67, 1.55),  # 1
    (10.8423, 0.1198, None),
    (10.0314, 0.23, 1.67),
    (3.7331, 0.0511, None),
    (3.129, 0.2556, 1.67),  # 5
    (3.2828, 0.1979, None),
    (8.4359, 0.4158, 1.55),
    (-10.498, 0.133, None),
    (40.5139, 0.2365, 1.67),
    (8.9429, 0.1289, None),  # 10
    (73.7002, 0.2723, 1.67),
    (30.084, 0.1124, None),
    (9.5034, 0.4465, 1.55),
    (-1.9611, 0.3623, None),
    (-3.4794, 0.3157, 1.54),  # 15
    (1.7053, 0.2697, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.5225, None),  # 18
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
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
