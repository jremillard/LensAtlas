"""Miniature camera lens, 7 elements, 4.09 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0696, 0.004018, 0.002019, 0.002232, -0.00369, 0.006126, -0.0045, 0.001202, 0.0, 0.0),
    3: (-97.2981, -0.01936, 0.094442, -0.14838, 0.14677, -0.0923, 0.033503, -0.00518, 0.0, 0.0),
    4: (11.7269, -0.13153, 0.24135, -0.33186, 0.32562, -0.21386, 0.090772, -0.0193, 0.0, 0.0),
    5: (1.4787, -0.12842, 0.20077, -0.26899, 0.32184, -0.2649, 0.14862, -0.02662, 0.0, 0.0),
    6: (66.6301, -0.083514, 0.029669, -0.20133, 0.57268, -1.1321, 1.4837, -1.2103, 0.58213, -0.12731),
    7: (88.6554, -0.11124, 0.011794, -0.08138, 0.07992, 0.11122, -0.43105, 0.57243, -0.35667, 0.084644),
    8: (17.6424, -0.15781, -0.01067, 0.22101, -1.1147, 2.9994, -4.7436, 4.4963, -2.3669, 0.53305),
    9: (-24.304, -0.12473, 0.046973, -0.06873, 0.047972, 0.040086, -0.10946, 0.094225, -0.03941, 0.006869),
    10: (79.7154, -0.036716, 0.10094, -0.1964, 0.21949, -0.17117, 0.091993, -0.03244, 0.006671, -0.00059),
    11: (-1.4119, 0.047327, -0.06331, 0.080676, -0.08865, 0.068776, -0.0353, 0.011282, -0.002, 0.000148),
    12: (-99.0, 0.10162, -0.22159, 0.17382, -0.10307, 0.048742, -0.01812, 0.004761, -0.00073, 4.82e-05),
    13: (-0.8337, 0.14784, -0.27728, 0.21083, -0.10764, 0.039161, -0.01009, 0.001748, -0.00018, 8.28e-06),
    14: (-51.4708, -0.1677, 0.039052, 0.029822, -0.02431, 0.008469, -0.00172, 0.000208, -1.4e-05, 4.13e-07),
    15: (-7.493, -0.13281, 0.074781, -0.02547, 0.005879, -0.001, 0.000128, -1.2e-05, 6.48e-07, -1.7e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4557, None),  # 1
    (1.6984, 0.642, 1.55),
    (22.2601, 0.0939, None),
    (5.1143, 0.21, 1.65),
    (2.2252, 0.3543, None),  # 5
    (13.1162, 0.3367, 1.55),
    (-10.6805, 0.2198, None),
    (-4.8967, 0.384, 1.65),
    (-11.3107, 0.405, None),
    (-18.6388, 0.67, 1.55),  # 10
    (-1.8651, 0.025, None),
    (16.0, 0.3648, 1.65),
    (50.0, 0.3617, None),
    (-9.4786, 0.3318, 1.55),
    (1.563, 0.2275, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.4042, None),  # 17
]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
