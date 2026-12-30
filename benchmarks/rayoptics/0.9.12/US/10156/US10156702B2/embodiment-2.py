"""Miniature camera lens, 6 elements, 4.32 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.74127, 0.015624, 0.0035172, 0.0073769, -0.018053, 0.012405, -0.0043991, 0.0),
    3: (16.771, 0.028209, 0.025805, -0.12805, 0.11089, -0.035881, 0.0021226, 0.0),
    4: (13.882, -0.05696, 0.14272, -0.3141, 0.32406, -0.15227, 0.026767, 0.0),
    5: (-2.3125, -0.072785, 0.20129, -0.36523, 0.42242, -0.24223, 0.054284, 0.0),
    6: (2.8181, -0.072224, 0.10689, -0.2356, 0.24796, -0.13032, 0.014399, 0.0051923),
    7: (90.0, -0.00013998, -0.14465, 0.44135, -0.79713, 0.78649, -0.41353, 0.089332),
    8: (-1.0, -0.033927, -0.33277, 0.83931, -1.3248, 1.1644, -0.54586, 0.10427),
    9: (-1.0, 0.0042102, -0.28905, 0.42125, -0.36771, 0.17113, -0.030149, 0.0),
    10: (-50.0, 0.12628, -0.33977, 0.32586, -0.25523, 0.12156, -0.029659, 0.003019),
    11: (19.315, 0.043489, -0.065011, 0.021682, -0.0044136, 0.0010843, -0.00020505, 1.4415e-05),
    12: (-5.3177, -0.31354, 0.2196, -0.10348, 0.032347, -0.0060745, 0.00061251, -2.5412e-05),
    13: (-6.3501, -0.14896, 0.086436, -0.039818, 0.011737, -0.0020368, 0.00018637, -6.8268e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.427, None),  # 1
    (1.702, 0.593, 1.545),
    (11.304, 0.085, None),
    (7.85, 0.23, 1.66),
    (1.876, 0.128, None),  # 5
    (2.414, 0.594, 1.584),
    (-88.14, 0.483, None),
    (-97.91, 0.32, 1.639),
    (100.0, 0.301, None),
    (-82.409, 0.511, 1.639),  # 10
    (17.091, 0.173, None),
    (2.623, 0.595, 1.544),
    (1.492, 0.35, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.419, None),  # 15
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
