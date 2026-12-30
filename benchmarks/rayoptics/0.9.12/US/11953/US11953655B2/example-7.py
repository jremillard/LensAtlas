"""Miniature camera lens, 7 elements, 4.22 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0581, -0.003862, 0.012485, -0.034354, 0.053163, -0.050271, 0.029293, -0.010277, 0.0019923, -0.00016444),
    2: (-1.0416, -0.033204, 0.15701, -0.26661, 0.26186, -0.1594, 0.058974, -0.012069, 0.0010058, 1.1331e-05),
    3: (0.4118, -0.12805, 0.34091, -0.55346, 0.54138, -0.33079, 0.11971, -0.021498, 0.00058476, 0.00024313),
    4: (0.0449, -0.11064, 0.17561, -0.20926, 0.086432, 0.093182, -0.15982, 0.10044, -0.031194, 0.0040294),
    5: (1.0135, -0.014441, 0.052202, -0.057793, 0.070695, -0.053826, 0.032182, -0.014358, 0.0036207, -0.00029982),
    6: (25.0, -0.017059, 0.0048793, 0.020538, -0.046205, 0.09027, -0.098233, 0.064125, -0.021896, 0.0031756),
    7: (-99.0, -0.080017, 0.055015, -0.21957, 0.3876, -0.41761, 0.26785, -0.087517, 0.0070389, 0.0019382),
    8: (-44.4561, -0.11785, 0.06878, -0.051143, -0.11054, 0.22791, -0.18564, 0.082781, -0.020441, 0.0022277),
    9: (-80.4026, -0.094637, -0.032561, 0.33842, -0.61116, 0.53053, -0.25566, 0.069356, -0.0099151, 0.00058792),
    10: (-55.6175, -0.071666, -0.226, 0.65958, -0.84728, 0.62068, -0.2742, 0.072207, -0.010437, 0.00063713),
    11: (-33.8418, 0.11962, -0.35082, 0.43115, -0.32735, 0.15933, -0.050006, 0.0096406, -0.0010181, 4.4253e-05),
    12: (-11.4835, 0.15611, -0.237, 0.16504, -0.061685, 0.011377, -0.00033469, -0.0002479, 4.1438e-05, -2.1036e-06),
    13: (-99.0, -0.12048, -0.10318, 0.12583, -0.053238, 0.012275, -0.0016854, 0.00013715, -6.0681e-06, 1.1086e-07),
    14: (-0.5335, -0.21294, 0.066166, -0.0094191, -0.0013946, 0.00093448, -0.00021069, 2.627e-05, -1.746e-06, 4.7295e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.3514, 0.746, 1.81),  # 1
    (6.809, 0.04, None),
    (3.3874, 0.24, 1.67),
    (1.7485, 0.1847, None),
    (3.8013, 0.507, 1.55),  # 5
    (17.6789, 0.3709, None),
    (85.486, 0.3859, 1.55),
    (23.375, 0.205, None),
    (4.1818, 0.25, 1.67),
    (3.3149, 0.2256, None),  # 10
    (3.2388, 0.5958, 1.55),
    (-5.173, 0.3692, None),
    (400.0, 0.3169, 1.54),
    (2.0355, 0.368, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.4, None),  # 16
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
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
