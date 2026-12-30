"""Miniature camera lens, 7 elements, 4.7 mm, f/1.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1358, 0.002858, 0.000328, 0.00028, -0.00177, 0.001684, -0.00076, 0.000183, -2.3e-05, 1.2e-06),
    2: (6.4764, -0.00737, 0.044865, -0.07393, 0.069862, -0.04228, 0.016453, -0.00396, 0.000534, -3.1e-05),
    3: (-6.6746, 0.030056, -0.01143, -0.02182, 0.030684, -0.02158, 0.009217, -0.00235, 0.000326, -1.9e-05),
    4: (-2.7352, -0.00605, 0.018636, -0.01513, 0.004489, -8.8e-05, -0.00013, 7.76e-06, -9.2e-06, 2.45e-06),
    5: (-0.3847, -0.02331, 0.048343, -0.08628, 0.10226, -0.07509, 0.034117, -0.0093, 0.001396, -8.9e-05),
    6: (-88.9328, -0.00107, -0.0174, 0.015443, -0.00918, -0.00157, 0.006744, -0.0044, 0.001259, -0.00014),
    7: (82.9533, -0.06293, 0.026995, -0.07785, 0.12183, -0.12324, 0.080407, -0.03164, 0.006793, -0.00061),
    8: (-99.0, 0.13198, -0.85054, 1.9271, -2.4852, 1.9503, -0.95221, 0.28366, -0.04735, 0.003402),
    9: (-94.4809, 0.25964, -1.0295, 2.1312, -2.5487, 1.8574, -0.84334, 0.23325, -0.036, 0.00238),
    10: (58.9868, 0.081882, -0.5655, 1.1022, -1.1848, 0.77067, -0.31153, 0.076402, -0.01037, 0.000596),
    11: (-1.4185, -0.04002, -0.12707, 0.25825, -0.30377, 0.20324, -0.08064, 0.018856, -0.00239, 0.000126),
    12: (-51.5488, 0.081718, -0.0019, -0.09196, 0.082239, -0.0374, 0.010217, -0.00169, 0.000155, -6.1e-06),
    13: (-1.953, -0.41305, 0.319, -0.19159, 0.085123, -0.02516, 0.004745, -0.00055, 3.54e-05, -9.8e-07),
    14: (-6.3628, -0.17948, 0.11094, -0.05372, 0.017266, -0.00336, 0.000393, -2.7e-05, 1.01e-06, -1.6e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.68, 1.1715, 1.55),  # 1
    (9.1298, 0.0575, None),
    (1.7352, 0.2799, 1.68),
    (1.2705, 0.359, None),
    (2.9073, 0.9102, 1.54),  # 5
    (8.2516, 0.4514, None),
    (15.7182, 0.4133, 1.54),
    (-90.1497, 0.0624, None),
    (-11.469, 0.3, 1.68),
    (20.5969, 0.0516, None),  # 10
    (1.9913, 0.4401, 1.62),
    (3.2703, 0.3799, None),
    (2.0193, 0.35, 1.54),
    (1.4319, 0.2208, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.6824, None),  # 16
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
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[2]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[3][0], 0.0, None)], first=3))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
