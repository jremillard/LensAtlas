"""Miniature camera lens, 5 elements, 3.16 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-1.2005, 0.10276, 0.95021, -7.7839, 38.889, -109.87, 164.24, -101.1),
    2: (-24.0841, 0.18659, -0.31328, -0.81688, 7.0893, -27.525, 39.549, -15.825),
    3: (97.4437, -0.27985, 1.285, -14.387, 75.291, -223.44, 338.17, -185.85),
    4: (-123.7705, -0.19955, -0.66397, 8.5898, -53.083, 174.67, -293.63, 211.4),
    5: (-83.8404, -0.65558, 0.56606, 0.60399, -11.18, 36.171, -53.032, 30.085),
    6: (4.6246, -0.67201, 1.0111, -1.8882, 2.4683, -1.5795, 0.43779, -0.044438),
    7: (-7.8003, -0.22912, 0.21482, -0.27488, 0.14744, -0.018371, -0.0061882, 0.0013312),
    8: (-10.5199, -0.38113, 0.72563, -0.65148, 0.32067, -0.088557, 0.01271, -0.00073134),
    9: (-1.157, 0.22123, -0.052749, 0.006096, -0.00034378, 8.723e-06, 1.4865e-08, 1.5417e-08),
    10: (100.0, 0.013063, -0.027405, 0.006385, -0.00062064, 2.784e-05, -5.3377e-07, 2.3561e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.0259, 0.4542, 1.5),  # 1
    (2.4816, 0.2029, None),
    (373.761, 0.2181, 1.54),
    (-20.1471, 0.2676, None),
    (-94.1094, 0.2304, 1.64),  # 5
    (5.2053, 0.299, None),
    (3.717, 0.6616, 1.54),
    (-1.3029, 0.2625, None),
    (-0.7813, 0.24, 1.54),
    (-315.5912, 0.2053, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.3336, None),  # 12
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
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
