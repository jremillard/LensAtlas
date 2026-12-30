"""Miniature camera lens, 8 elements, 3.45 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.8475, 0.028822, -0.00098287, 0.063303, -0.27124, 0.49975, -0.50565, 0.28922, -0.088091, 0.011069),
    2: (-34.8985, 0.011311, -0.049029, 0.087807, -0.26983, 0.45232, -0.43236, 0.24088, -0.0731, 0.0093343),
    3: (-20.3812, 0.010472, -0.011174, -0.22284, 0.45974, -0.35519, 0.05485, 0.093964, -0.060404, 0.011293),
    4: (-99.0, -0.01568, -0.096233, 0.50855, -2.1585, 5.0841, -6.7424, 5.1221, -2.0846, 0.35262),
    5: (-57.9326, 0.33597, -1.5112, 4.3816, -9.5063, 13.831, -12.975, 7.5569, -2.47, 0.34308),
    6: (-11.8858, -0.17898, 0.72948, -2.8464, 7.1639, -12.791, 15.146, -10.974, 4.393, -0.74337),
    7: (-3.1557, -0.1328, 0.053982, 0.15092, -0.10206, -1.4348, 3.3373, -3.1182, 1.369, -0.23301),
    8: (95.6461, -0.34717, 0.98619, -1.3336, 0.80438, -0.26347, 0.31979, -0.42031, 0.2281, -0.043576),
    9: (-9.7012, -0.34468, 1.8499, -3.8712, 3.9422, -1.2767, -1.4263, 1.7729, -0.76256, 0.12024),
    10: (13.2544, -0.21477, 1.8044, -4.7535, 6.8211, -5.9706, 3.2412, -1.0566, 0.18626, -0.013125),
    11: (-7.1987, -0.3221, 1.0687, -2.3211, 3.1577, -2.9835, 1.9755, -0.85896, 0.2071, -0.018831),
    12: (-58.4366, -0.16803, -0.16273, 1.1061, -2.3135, 2.5531, -1.6218, 0.58419, -0.10709, 0.007276),
    13: (-16.3844, 0.17829, -0.68839, 1.2744, -1.684, 1.4132, -0.74871, 0.24644, -0.046139, 0.0037538),
    14: (-18.6902, 0.07554, -0.063781, -0.044582, 0.067569, -0.032222, 0.0061184, 0.00018172, -0.00023455, 2.4659e-05),
    15: (-13.0696, -0.53059, 0.4993, -0.41686, 0.32349, -0.17582, 0.059054, -0.011664, 0.0012425, -5.5072e-05),
    16: (-7.0648, -0.22649, 0.1553, -0.084005, 0.033987, -0.0094437, 0.0017082, -0.00018953, 1.1603e-05, -2.9844e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8064, 0.7232, 1.547),  # 1
    (5.735, 0.2267, None),
    (-7.1391, 0.2, 1.668),
    (-488.0, 0.1183, None),
    (2.2902, 0.2519, 1.547),  # 5
    (2.5963, 0.1252, None),
    (4.1795, 0.3889, 1.547),
    (-12.197, 0.0966, None),
    (-2.5638, 0.2, 1.658),
    (-5.4318, 0.0467, None),  # 10
    (4.0901, 0.2799, 1.658),
    (2.1985, 0.0896, None),
    (1.2923, 0.4321, 1.621),
    (3.1861, 0.5128, None),
    (1.9887, 0.2569, 1.537),  # 15
    (1.0352, 0.1911, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.3601, None),  # 18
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
radius, thickness, index = ROWS[14]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
radius, thickness, index = ROWS[6]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
print(json.dumps(out))
