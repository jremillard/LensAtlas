"""Wide-angle lens, 6 elements, 2.086 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0, 0.14147, -0.087316, 0.047605, -0.019348, 0.005648, -0.0011407, 0.00015128, -1.1787e-05, 4.0396e-07),
    3: (0.0, 0.16886, -0.068516, -0.031707, 0.098065, -0.093729, 0.045862, -0.01234, 0.0017475, -0.00010237),
    4: (0.0, -0.11044, -0.095302, -0.10199, 0.018562, 1.0778, -2.2105, 2.2554, -1.3207, 0.34869),
    5: (0.0, -0.043208, -0.16307, 0.58303, -4.8207, 37.764, -148.92, 324.72, -371.74, 175.33),
    6: (0.0, -0.0066213, -0.51827, 9.3216, -104.68, 711.74, -3001.9, 7640.1, -10738.0, 6389.1),
    7: (0.0, -0.23666, -0.058591, 1.0309, -10.298, 51.483, -154.11, 274.08, -268.31, 110.48),
    8: (0.0, -0.48849, 0.55104, -2.8953, 10.163, -23.346, 33.286, -25.421, 6.557, 1.4181),
    9: (0.0, -0.3184, 0.50271, -1.3376, 3.0668, -4.7449, 4.7804, -2.9941, 1.0561, -0.15983),
    10: (0.0, -0.10163, 0.2837, -0.72406, 1.4095, -1.8414, 1.5319, -0.788, 0.23035, -0.029244),
    11: (-1.0, 0.42389, -0.73578, 1.0579, -1.1336, 0.85496, -0.41723, 0.12044, -0.01791, 0.00097948),
    12: (-30.0, -0.060413, -0.034283, 0.046691, -0.02294, 0.0063001, -0.0010312, 9.933e-05, -5.1602e-06, 1.1007e-07),
    13: (-4.4813, -0.071462, 0.023494, -0.0045525, 0.00032446, 4.6114e-05, -1.3224e-05, 1.329e-06, -6.25e-08, 1.0949e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.9, None),  # 1
    (-17.693, 0.39, 1.5352),
    (3.241, 0.96, None),
    (2.252, 0.324, 1.614),
    (3.334, 0.276, None),  # 5
    (4.915, 0.53, 1.5352),
    (-2.183, 0.254, None),
    (-1031.142, 0.28, 1.6713),
    (4.629, 0.162, None),
    (-13.387, 1.095, 1.5352),  # 10
    (-0.768, 0.332, None),
    (4.522, 0.28, 1.6067),
    (0.794, 0.467, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.44, None),  # 15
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
