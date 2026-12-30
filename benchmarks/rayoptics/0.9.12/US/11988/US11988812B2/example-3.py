"""Miniature camera lens, 8 elements, 3.69 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.3444, -0.00868, 0.013981, -0.11821, 0.39506, -0.71759, 0.7689, -0.48731, 0.16914, -0.02513),
    2: (7.5151, -0.02087, -0.09373, 0.44469, -1.3017, 2.4306, -2.8739, 2.0743, -0.83274, 0.1422),
    3: (80.0, -0.06682, -0.06753, 0.081223, -0.19553, 0.61152, -1.0719, 1.005, -0.48662, 0.096256),
    4: (-8.285, -0.05342, -0.17338, 0.39053, -0.4706, 0.31622, -0.11806, 0.032364, -0.01631, 0.005261),
    5: (2.3799, -0.16806, -0.1137, 0.2712, -0.13036, -0.35261, 0.67422, -0.51837, 0.195, -0.02961),
    6: (-0.1725, -0.14119, -0.07822, 0.29082, -0.42187, 0.36006, -0.19512, 0.06843, -0.01452, 0.001425),
    7: (-5.1951, 0.007538, -0.00445, -0.00699, 0.036073, -0.03601, -0.00737, 0.026078, -0.01264, 0.001941),
    8: (0.0244, -0.00572, 0.070437, -0.11571, 0.12704, -0.08238, 0.028268, -0.00368, -0.0002, 4.05e-05),
    9: (-3.3021, -0.04029, 0.072861, -0.1224, 0.14682, -0.11783, 0.060813, -0.0193, 0.003445, -0.00027),
    10: (-3.9254, -0.08074, 0.046066, -0.05949, 0.061597, -0.04354, 0.020599, -0.00636, 0.001173, -9.8e-05),
    11: (0.2257, -0.12777, 0.049183, -0.07393, 0.071688, -0.04764, 0.022307, -0.00712, 0.001357, -0.00011),
    12: (-0.0123, -0.10297, 0.024036, -0.0329, 0.029094, -0.01517, 0.004977, -0.0011, 0.000158, -1.1e-05),
    13: (-2.4427, -0.00099, -0.02368, 0.002816, -0.00067, 0.000146, -0.00041, 0.000356, -0.00011, 1.24e-05),
    14: (-80.0, 0.056442, -0.04169, 0.014346, -0.00241, 4.53e-05, 4.72e-05, -6.7e-06, 3.15e-07, -2.1e-09),
    15: (-0.1256, -0.0813, 0.045088, -0.00313, -0.00277, 0.000927, -0.00014, 1.12e-05, -4.8e-07, 8.71e-09),
    16: (-20.0275, -0.04604, 0.017096, -0.00115, -0.00121, 0.000441, -7.3e-05, 6.67e-06, -3.2e-07, 6.34e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.4776, 0.2492, 1.59),  # 1
    (5.0411, 0.3254, None),
    (32.6803, 0.2016, 1.49),
    (-6.871, 0.1, None),
    (3.4426, 0.2, 1.76),  # 5
    (2.1041, 0.3026, None),
    (-8.0642, 0.6816, 1.62),
    (-1.8216, 0.1, None),
    (-5.5874, 0.3644, 1.69),
    (-9.7303, 0.1, None),  # 10
    (2.1067, 0.2, 1.7),
    (2.0445, 0.848, None),
    (4.9159, 0.3033, 1.55),
    (-100.0, 0.5758, None),
    (-3.871, 0.2, 1.65),  # 15
    (3.1307, 0.2249, None),
    (0.0, 0.2, 1.52),
    (0.0, 0.0811, None),  # 18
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
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
print(json.dumps(out))
