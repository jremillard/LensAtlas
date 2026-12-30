"""Miniature camera lens, 7 elements, 5.61 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0023, -0.0029326, -0.037276, 0.10117, -0.17852, 0.18656, -0.12055, 0.047375, -0.010356, 0.00096332),
    3: (99.0, -0.18376, 0.85946, -1.8573, 2.4213, -2.0004, 1.0505, -0.33884, 0.061044, -0.004689),
    4: (99.0, -0.26681, 1.1578, -2.5791, 3.4622, -2.9246, 1.5189, -0.44815, 0.061547, -0.0017668),
    5: (99.0, -0.047876, 0.53319, -2.0221, 4.1311, -4.9706, 3.5991, -1.5327, 0.35186, -0.033458),
    6: (-68.3397, 0.28631, -0.51879, 0.36754, 0.83817, -1.9815, 1.8371, -0.90327, 0.2362, -0.026774),
    7: (-99.0, 0.42228, -0.87542, 1.4479, -0.28996, -3.1197, 6.2373, -5.8448, 2.8101, -0.55553),
    8: (8.6236, 0.12999, -0.33666, 1.0421, -1.7466, 1.8523, -1.2196, 0.44151, -0.059776, -0.0039149),
    9: (-1.2772, -0.070412, 0.18642, -0.4734, 1.2488, -2.4095, 2.95, -2.1367, 0.80635, -0.11795),
    10: (-85.577, -0.15321, -0.24765, 0.020754, 1.5384, -5.6623, 10.565, -11.19, 6.3164, -1.4598),
    11: (-22.4276, -0.1434, -0.02483, -0.15132, 1.0748, -2.7297, 4.1411, -3.7444, 1.87, -0.3944),
    12: (0.9023, 0.13574, -0.35687, 0.4714, -0.45513, 0.35455, -0.2077, 0.078063, -0.015876, 0.0013048),
    13: (-99.0, -0.08567, 0.35446, -0.59143, 0.48121, -0.21398, 0.046993, -0.0015154, -0.0012944, 0.00017646),
    14: (41.1187, -0.3636, 0.82148, -1.0388, 0.75573, -0.34212, 0.10018, -0.018714, 0.0020424, -9.9336e-05),
    15: (63.1513, -0.32267, 0.4854, -0.54239, 0.40397, -0.20486, 0.06925, -0.014646, 0.0017328, -8.7144e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4408, None),  # 1
    (1.7756, 0.8095, 1.55),
    (-17.8875, 0.0389, None),
    (100.0, 0.2072, 1.67),
    (30.0, 0.0768, None),  # 5
    (-4.5759, 0.2246, 1.64),
    (-18.2915, 0.1082, None),
    (3.7977, 0.4323, 1.55),
    (2.7132, 0.534, None),
    (4.3494, 0.2, 1.61),  # 10
    (3.803, 1.2169, None),
    (-2.6911, 0.2, 1.55),
    (129.778, 0.0827, None),
    (15.0576, 0.5669, 1.67),
    (16.6515, 0.0665, None),  # 15
    (0.0, 0.12, 1.52),
    (0.0, 0.3656, None),  # 17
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
radius, thickness, index = ROWS[13]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[14][0], 0.0, None)], first=14))
print(json.dumps(out))
