"""Miniature camera lens, 6 elements, 4.23 mm, f/1.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-9.0161, 0.18427, -0.13752, 0.069792, 0.086539, -0.21074, 0.19358, -0.09193, 0.021141, -0.00171),
    3: (37.204, -0.07421, 0.074385, 0.074998, -0.44125, 0.78856, -0.77008, 0.41971, -0.11394, 0.010731),
    4: (1.3495, -0.09166, 0.18657, -0.32365, 0.66748, -1.1885, 1.4414, -1.0761, 0.4471, -0.07879),
    5: (-19.9848, 0.023552, 0.004578, 0.15359, -0.43497, 0.55938, -0.29069, -0.05001, 0.11401, -0.0314),
    6: (-99.0, -0.07534, 0.11094, -0.61912, 1.738, -3.1304, 3.5069, -2.3473, 0.84031, -0.119),
    7: (99.0, -0.08901, 0.025627, 0.025839, -0.25914, 0.52506, -0.58146, 0.38143, -0.13954, 0.022132),
    8: (-59.4942, -0.1192, 0.008776, -0.01241, 0.15814, -0.33642, 0.32969, -0.17107, 0.045759, -0.005),
    9: (-26.7311, -0.04932, -0.12154, 0.25723, -0.27156, 0.17601, -0.07103, 0.017292, -0.00232, 0.000131),
    10: (-99.0, -0.01401, -0.05433, 0.063581, -0.03314, 0.010008, -0.00188, 0.000222, -1.6e-05, 5.68e-07),
    11: (-5.9488, -0.09901, 0.068458, -0.04227, 0.016624, -0.00233, -0.0004, 0.000178, -2.2e-05, 9.76e-07),
    12: (-1.8098, -0.11579, 0.051724, -0.01574, 0.003865, -0.00067, 7.57e-05, -5.2e-06, 2.03e-07, -3.4e-09),
    13: (-8.1693, -0.06378, 0.02633, -0.00782, 0.00157, -0.00021, 1.93e-05, -1.1e-06, 3.5e-08, -5e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4695, None),  # 1
    (1.8128, 0.7062, 1.55),
    (8.7171, 0.048, None),
    (8.1705, 0.2403, 1.67),
    (3.9314, 0.4985, None),  # 5
    (820.0739, 0.3753, 1.65),
    (-164.627, 0.2641, None),
    (3.8093, 0.235, 1.67),
    (2.651, 0.166, None),
    (59.8191, 1.0139, 1.55),  # 10
    (-1.5897, 0.7135, None),
    (-6.1889, 0.3325, 1.54),
    (1.8297, 0.3434, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3033, None),  # 15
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
