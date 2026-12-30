"""Miniature camera lens, 6 elements, 6.08 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.074, 0.000316, -0.0008, -0.0008, 0.001917, -0.00119, 0.0, 0.0),
    3: (-55.7248, -0.03584, 0.15939, -0.17455, 0.086221, -0.01633, 0.0, 0.0),
    4: (-23.0595, -0.069, 0.26589, -0.27525, 0.13444, -0.0248, 0.0, 0.0),
    5: (1.9574, -0.00867, 0.21138, -0.20394, 0.22975, -0.11336, 0.0, 0.0),
    6: (5.045, 0.007324, 0.19937, -0.11949, 0.17858, -0.09538, 0.0, 0.0),
    7: (-3.7882, -0.00532, 0.14525, -0.0182, 0.009792, 0.08685, 0.0, 0.0),
    8: (-55.8988, -0.15937, -0.3248, 0.16759, 0.18962, -0.23655, 0.0, 0.0),
    9: (-36.2019, -0.01928, -0.44455, 0.54896, -0.32035, 0.078567, 0.0, 0.0),
    10: (21.7073, 0.024841, 0.066141, -0.05453, 0.015923, -0.00194, 0.0, 0.0),
    11: (-99.0, -0.03163, 0.16581, -0.09983, 0.024071, -0.00228, 0.0, 0.0),
    12: (-21.3043, -0.24119, 0.18629, -0.13797, 0.064838, -0.01566, 0.001808, -7.7255e-05),
    13: (-99.0, -0.21927, 0.16014, -0.09912, 0.035682, -0.00646, 0.000376, 2.1533e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6124, None),  # 1
    (1.5629, 0.96, 1.55),
    (-16.9173, 0.05, None),
    (12.5786, 0.23, 1.67),
    (3.0409, 0.2925, None),  # 5
    (5.4369, 0.2122, 1.55),
    (1.8715, 0.3557, None),
    (5.2972, 0.23, 1.55),
    (5.225, 0.0736, None),
    (8.5124, 0.2683, 1.65),  # 10
    (-3626.35, 1.4538, None),
    (-3.5527, 0.4408, 1.55),
    (500.0, 0.297, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.4361, None),  # 15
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
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
