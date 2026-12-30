"""Miniature camera lens, 7 elements, 3.74 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (2.20625, -0.0175513, -0.0396576, 0.0870611, -0.176322, 0.167677, -0.0701622),
    3: (-1.0, 0.0306838, 0.0561015, -0.11711, 0.0972894, -0.0238813, -0.00974824),
    4: (0.737774, -0.127831, 0.153096, -0.143188, -0.0149053, 0.103153, -0.0568855),
    5: (-4.6087, -0.036714, 0.091477, -0.102582, 0.0513291, -0.0157919, 0.00340552),
    6: (-8.5, -0.0257989, -0.0155297, 0.0226274, -0.0391197, 0.0170202, 0.0),
    7: (-1.0, -0.105499, 0.0332319, -0.0193231, -0.00707693, 0.00221073, 0.0),
    8: (-12.5015, -0.138805, 0.00414127, 0.0153781, -0.0101486, -0.00920265, 0.00446565),
    9: (-1.0, -0.0634312, -0.0460031, 0.011632, -0.00246831, -0.000859666, 0.0017466),
    10: (-3.56188, 0.24211, -0.321783, 0.232868, -0.142663, 0.0587983, -0.00987907),
    11: (-13.5942, 0.0814332, -0.110006, 0.069119, -0.0364787, 0.0128753, -0.00175963),
    12: (-3.39853, -0.107531, 0.0454702, -0.0184675, 0.00221076, -0.000265924, 0.000112042),
    13: (-4.40903, -0.0145461, -0.0161418, 0.0248627, -0.0118993, 0.00254456, -0.000206928),
    14: (-2.12503, -0.0453039, 0.0165877, -0.000883767, -8.66834e-05, -3.82312e-06, 1.23641e-06),
    15: (-20.0964, -0.0263996, 0.00643803, -0.00144751, 0.00016118, -1.33173e-05, 6.78805e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.2, None),  # 1
    (2.03641, 0.498, 1.544),
    (-23.5516, 0.03, None),
    (2.62798, 0.22, 1.65),
    (1.62205, 0.426, None),  # 5
    (248.6645, 0.508, 1.544),
    (-44.7427, 0.132, None),
    (4.6253, 0.365, 1.544),
    (24.2818, 0.241, None),
    (-1.59619, 0.25, 1.65),  # 10
    (-2.35731, 0.03, None),
    (3.574, 0.825, 1.544),
    (-2.06324, 0.457, None),
    (-1.89441, 0.32, 1.544),
    (2.83764, 0.35, None),  # 15
    (0.0, 0.145, 1.517),
    (0.0, 0.204, None),  # 17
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
