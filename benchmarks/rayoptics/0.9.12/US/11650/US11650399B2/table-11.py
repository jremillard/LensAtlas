"""Miniature camera lens, 7 elements, 3.91 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.0562, 0.0033, 0.002435, 0.000225, 0.000363, 0.001002, -0.00159, 0.000579, 0.0, 0.0),
    3: (-98.4759, -0.02103, 0.08968, -0.15059, 0.17617, -0.14032, 0.066866, -0.01402, 0.0, 0.0),
    4: (11.0211, -0.1409, 0.25411, -0.3346, 0.31129, -0.18939, 0.075004, -0.01706, 0.0, 0.0),
    5: (1.5715, -0.13969, 0.22743, -0.28672, 0.3086, -0.23113, 0.13538, -0.02346, 0.0, 0.0),
    6: (65.327, -0.08573, 0.037429, -0.25877, 0.89774, -2.2628, 3.7613, -3.8881, 2.3035, -0.59143),
    7: (89.1622, -0.11918, 0.044041, -0.22687, 0.55321, -0.95025, 1.0442, -0.66205, 0.22591, -0.03689),
    8: (17.7676, -0.16705, -0.0334, 0.46526, -2.2351, 6.0551, -9.9471, 9.8426, -5.3874, 1.2544),
    9: (2.1491, -0.1317, 0.030846, 0.018209, -0.21543, 0.52442, -0.66851, 0.48726, -0.19327, 0.032687),
    10: (55.9279, -0.041665, 0.13797, -0.28158, 0.33781, -0.2792, 0.15589, -0.0563, 0.011818, -0.00108),
    11: (-1.426, 0.028928, -0.01557, -0.00357, 0.013004, -0.00572, -0.00381, 0.004035, -0.00121, 0.000122),
    12: (-54.1682, 0.12179, -0.27611, 0.21286, -0.10474, 0.038736, -0.01346, 0.003924, -0.00067, 4.67e-05),
    13: (-99.0, 0.20678, -0.37426, 0.2994, -0.15493, 0.055206, -0.01379, 0.002337, -0.00024, 1.09e-05),
    14: (-9.7314, -0.17652, 0.034654, 0.03897, -0.02912, 0.009781, -0.00192, 0.000226, -1.5e-05, 4.19e-07),
    15: (-7.726, -0.14614, 0.073685, -0.01975, 0.001938, 0.00039, -0.00016, 2.18e-05, -1.4e-06, 3.76e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.4291, None),  # 1
    (1.6407, 0.572, 1.55),
    (19.3098, 0.1195, None),
    (4.7717, 0.21, 1.65),
    (2.0629, 0.3204, None),  # 5
    (12.2592, 0.3286, 1.55),
    (-10.0005, 0.1951, None),
    (-4.7712, 0.3575, 1.65),
    (-7.9704, 0.4352, None),
    (-14.3698, 0.5053, 1.55),  # 10
    (-2.0671, 0.0632, None),
    (14.5767, 0.3647, 1.65),
    (-300.0, 0.4042, None),
    (-11.9497, 0.26, 1.55),
    (1.5182, 0.1998, None),  # 15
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
