"""Miniature camera lens, 6 elements, 4.41 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.47444, -0.012016, 0.036421, -0.084664, 0.086548, -0.047134, 0.009334, 0.0),
    2: (-57.676, -0.2904, 0.55183, -0.58352, 0.34764, -0.11272, 0.015899, 0.0),
    3: (-8.7432, -0.30731, 0.65169, -0.72052, 0.45189, -0.15068, 0.021963, 0.0),
    4: (-13.161, -0.098478, 0.19477, -0.22763, 0.12755, -0.026565, 0.0, 0.0),
    6: (11.664, -0.17574, -0.023382, 0.026829, 0.024435, 0.0, 0.0, 0.0),
    7: (2.3245, -0.11801, -0.07994, 0.092615, -0.080446, 0.050805, 0.0, 0.0),
    8: (-10.362, 0.1772, -0.19197, 0.11731, -0.10619, 0.038757, 0.0, 0.0),
    9: (-4.1494, -0.032251, 0.11003, -0.08528, -0.0036002, 0.020821, -0.0049721, 0.0),
    10: (-7.8456, 0.0036103, -0.12189, 0.094385, -0.067215, 0.025649, -0.0034205, 0.0),
    11: (-1.1923, -0.092687, -0.00016031, -0.011038, 0.010638, -0.0034537, 0.00044569, -1.6455e-05),
    12: (0.0, -0.26358, 0.14129, -0.046623, 0.013389, -0.0032976, 0.00048175, -2.8149e-05),
    13: (-7.8018, -0.13642, 0.064517, -0.024513, 0.0059165, -0.00072145, 2.5779e-05, 1.0844e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.885, 0.761, 1.544),  # 1
    (26.37, 0.034, None),
    (316.487, 0.23, 1.66),
    (11.215, 0.2, None),
    (0.0, 0.461, None),  # 5
    (5.799, 0.245, 1.66),
    (4.203, 0.267, None),
    (-3.924, 0.302, 1.639),
    (-5.009, 0.088, None),
    (1.442, 0.321, 1.544),  # 10
    (1.851, 0.573, None),
    (4.384, 0.542, 1.515),
    (1.844, 0.4, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.386, None),  # 15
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
print(json.dumps(out))
