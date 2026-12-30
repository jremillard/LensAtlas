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
    2: (-0.0799, 0.000273, -9.8e-05, -0.00151, 0.001853, -0.00102, 0.0, 0.0),
    3: (-99.0, -0.04157, 0.19228, -0.21347, 0.10707, -0.02085, 0.0, 0.0),
    4: (-99.0, -0.08497, 0.34526, -0.37248, 0.19056, -0.03921, 0.0, 0.0),
    5: (0.4074, -0.04064, 0.28362, -0.24068, 0.1721, -0.08382, 0.0, 0.0),
    6: (8.2825, 0.025071, 0.16503, 0.012716, -0.04592, 0.033585, 0.0, 0.0),
    7: (-1.2285, 0.038966, 0.052233, 0.25646, -0.39616, 0.34247, 0.0, 0.0),
    8: (-99.0, -0.26947, -0.13609, 0.092811, 0.11214, -0.22482, 0.0, 0.0),
    9: (-36.3679, -0.12062, -0.24502, 0.42099, -0.31734, 0.10528, 0.0, 0.0),
    10: (9.4764, -0.0066, 0.089727, -0.06074, 0.01502, -0.00145, 0.0, 0.0),
    11: (-99.0, -0.01135, 0.17049, -0.11254, 0.028983, -0.00284, 0.0, 0.0),
    12: (-44.5577, -0.24575, 0.19915, -0.12906, 0.052125, -0.01107, 0.001121, -4.0371e-05),
    13: (99.0, -0.17316, 0.092369, -0.03705, 0.005454, 0.001352, -0.00063, 6.8432e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.6161, None),  # 1
    (1.5575, 0.96, 1.55),
    (-14.321, 0.05, None),
    (-931.319, 0.23, 1.67),
    (3.458, 0.2969, None),  # 5
    (4.1893, 0.2455, 1.55),
    (2.4689, 0.4053, None),
    (68.4332, 0.23, 1.55),
    (3.9444, 0.064, None),
    (6.3003, 0.2699, 1.65),  # 10
    (-31.337, 1.3822, None),
    (-3.546, 0.5062, 1.55),
    (1000.0, 0.2575, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.4025, None),  # 15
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
