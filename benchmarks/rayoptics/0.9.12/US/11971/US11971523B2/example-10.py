"""Miniature camera lens, 8 elements, 4.25 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0577, -0.00325, 0.008256, -0.02477, 0.028395, -0.00538, -0.0218, 0.023864, -0.01003, 0.001555),
    2: (4.3788, 0.0015, -0.05649, 0.21718, -0.55083, 0.8406, -0.78789, 0.44359, -0.13699, 0.017684),
    3: (72.1527, -0.12353, 0.091791, -0.18406, 0.30794, -0.3924, 0.36096, -0.22054, 0.078448, -0.01232),
    4: (0.3312, -0.12252, 0.10309, -0.12213, 0.0557, 0.045214, -0.08243, 0.053468, -0.0175, 0.002379),
    5: (1.0069, -0.0192, 0.028642, -0.04982, 0.046389, -0.04856, 0.04945, -0.03298, 0.012475, -0.00207),
    6: (4.4094, 0.01438, -0.06317, 0.11554, -0.14869, 0.1408, -0.09552, 0.043094, -0.01036, 0.000828),
    7: (80.0, 0.077826, -0.11214, 0.092793, 0.006124, -0.1338, 0.1569, -0.08199, 0.020624, -0.00202),
    8: (80.0, 0.029023, -0.0683, 0.064645, -0.00875, -0.07079, 0.078316, -0.03474, 0.006797, -0.00045),
    9: (-80.0, -0.05882, -0.14202, 0.30851, -0.44312, 0.52361, -0.46276, 0.25844, -0.07846, 0.009794),
    10: (78.1219, 0.000301, -0.2015, 0.34734, -0.38981, 0.35769, -0.25795, 0.1254, -0.03452, 0.004021),
    11: (18.8832, 0.035366, -0.10129, 0.070865, -0.00799, -0.04423, 0.049277, -0.02613, 0.007118, -0.00079),
    12: (31.7718, 0.002598, -0.04682, 0.033529, -0.02204, 0.009266, -0.00191, -0.00023, 0.000185, -2.7e-05),
    13: (32.3295, -0.06176, -0.06059, 0.065531, -0.09584, 0.099875, -0.06623, 0.026773, -0.00602, 0.000573),
    14: (20.121, 0.024114, -0.04638, 0.026968, -0.00916, 0.001693, -0.00013, -4.9e-06, 1.27e-06, -3e-08),
    15: (-5.1982, -0.00901, 0.020515, -0.00074, -0.00637, 0.003596, -0.00103, 0.000173, -1.7e-05, 6.97e-07),
    16: (-8.3811, -0.05693, 0.033003, -0.01405, 0.004155, -0.00085, 0.000119, -1.1e-05, 5.77e-07, -1.3e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1421, 0.5041, 1.54),  # 1
    (6.054, 0.2808, None),
    (11.0805, 0.2, 1.7),
    (2.4774, 0.0636, None),
    (3.0155, 0.5731, 1.62),  # 5
    (-5.966, 0.1547, None),
    (153.9887, 0.2, 1.61),
    (-100.0, 0.302, None),
    (22.8903, 0.188, 1.7),
    (33.817, 0.2243, None),  # 10
    (8.841, 0.428, 1.75),
    (9.6472, 0.565, None),
    (9.9125, 0.5509, 1.54),
    (11.9818, 0.2508, None),
    (-5.2498, 0.495, 1.72),  # 15
    (4.3075, 0.1696, None),
    (0.0, 0.2, 1.52),
    (0.0, 0.1, None),  # 18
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
radius, thickness, index = ROWS[4]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
print(json.dumps(out))
