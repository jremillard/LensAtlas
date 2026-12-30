"""Miniature camera lens, 6 elements, 6.1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.16893, 0.011604, -0.0054101, 0.037435, -0.044881, 0.023439, 7.8203e-09),
    3: (-84.771, 0.0072658, 0.12022, -0.20016, 0.19638, -0.080749, 0.0),
    4: (33.006, -0.11384, 0.31013, -0.36324, 0.32472, -0.1631, 0.0),
    5: (0.31298, -0.13817, 0.40136, -0.49512, 1.0291, -0.69173, 0.0),
    6: (-90.0, 0.055111, 0.11259, -0.042268, 0.1414, 0.037814, -0.17753),
    7: (38.719, 0.11133, 0.13082, -0.3666, 0.38664, -0.22648, -1.4794e-08),
    8: (-51.077, -0.01292, 0.014081, -0.036309, -0.016925, 0.0, 0.0),
    9: (-8.6335, -0.012607, -0.01024, 0.00072976, -0.0034278, 0.0, 0.0),
    10: (-1.0, -0.014802, -0.11592, 0.079716, -0.032911, 0.0036746, -0.0011429),
    11: (-1.3153, 0.041599, -0.10045, 0.096152, -0.036752, 0.005262, -0.00024013),
    12: (-2.6671, -0.27281, 0.34374, -0.17026, 0.041086, -0.0039531, -3.843e-05),
    13: (-4.6271, -0.30965, 0.28242, -0.13277, 0.035383, -0.0054164, 0.0003856),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.511, None),  # 1
    (1.443, 0.755, 1.544),
    (-12.99, 0.035, None),
    (8.114, 0.246, 1.639),
    (1.995, 0.225, None),  # 5
    (65.131, 0.24, 1.53),
    (6.015, 0.231, None),
    (9.462, 1.193, 1.53),
    (3.053, 0.431, None),
    (34.515, 0.354, 1.544),  # 10
    (-3.328, 0.713, None),
    (-1.153, 0.562, 1.583),
    (-1.757, 0.3, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.338, None),  # 15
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
