"""Miniature camera lens, 8 elements, 3.52 mm, f/1.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.6508, 0.025144, 0.028771, -0.13603, 0.28336, -0.35327, 0.26772, -0.12074, 0.029186, -0.0028771),
    2: (-47.0275, 0.064299, -0.27091, 0.50319, -0.68113, 0.58811, -0.30758, 0.09189, -0.013676, 0.00066797),
    3: (99.0, 0.10381, -0.47881, 0.96007, -1.2487, 0.99003, -0.40703, 0.042243, 0.024629, -0.0065028),
    4: (93.8075, 0.035279, -0.34124, 1.0363, -2.0775, 2.5744, -1.9136, 0.81521, -0.16853, 0.0092139),
    5: (-43.5408, 0.36054, -1.5622, 4.6434, -9.5282, 12.497, -10.482, 5.5146, -1.6555, 0.21416),
    6: (-11.9445, -0.12562, 0.21663, -0.43579, 0.88163, -2.3868, 3.7675, -3.0655, 1.2577, -0.20896),
    7: (-7.1586, -0.16469, 0.35789, -1.5273, 4.8567, -9.8649, 11.903, -8.2517, 3.0429, -0.46286),
    8: (93.5354, -0.23783, 0.098711, 1.2479, -3.4267, 4.0218, -2.5097, 0.83748, -0.13158, 0.0065758),
    9: (-5.6882, -0.24431, 1.018, -1.7352, 1.7984, -1.7688, 1.7111, -1.1453, 0.42062, -0.063928),
    10: (9.374, -0.13133, 1.2105, -3.0329, 4.2703, -3.8822, 2.3266, -0.88267, 0.18975, -0.017374),
    11: (5.8221, -0.35357, 1.1334, -2.2825, 2.9219, -2.4201, 1.2157, -0.31555, 0.018019, 0.005795),
    12: (-65.4833, -0.48605, 1.059, -1.948, 2.7723, -2.9083, 2.1186, -0.99863, 0.27033, -0.031428),
    13: (-21.5837, 0.18218, -0.81449, 1.4531, -1.79, 1.4098, -0.67687, 0.18073, -0.020966, 0.0002246),
    14: (-26.2205, 0.14239, -0.23711, 0.20488, -0.13173, 0.063488, -0.021287, 0.0045111, -0.0005331, 2.6538e-05),
    15: (-4.3288, -0.50464, 0.58645, -0.42408, 0.20986, -0.069842, 0.015012, -0.0019694, 0.00014174, -4.2377e-06),
    16: (-7.8234, -0.26366, 0.25782, -0.16603, 0.069605, -0.019012, 0.0033499, -0.00036675, 2.2629e-05, -5.9838e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0764, 0.6259, 1.547),  # 1
    (4.8015, 0.1383, None),
    (-584.4666, 0.2, 1.668),
    (12.1482, 0.0522, None),
    (1.9975, 0.2698, 1.547),  # 5
    (2.2589, 0.165, None),
    (3.6787, 0.4785, 1.547),
    (-12.3083, 0.0996, None),
    (-2.6502, 0.2, 1.658),
    (-5.0726, 0.1982, None),  # 10
    (6.6189, 0.321, 1.658),
    (3.5335, 0.1843, None),
    (1.5137, 0.6154, 1.621),
    (3.4591, 0.48, None),
    (4.2762, 0.252, 1.537),  # 15
    (1.2854, 0.1925, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.3379, None),  # 18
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
