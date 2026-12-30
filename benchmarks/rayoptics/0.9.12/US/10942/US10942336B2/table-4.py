"""Miniature camera lens, 7 elements, 4.43 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-11.365, 0.20885, -0.2883, 0.35744, -0.33502, 0.10938, 0.13432, -0.19219, 0.097309, -0.017932),
    2: (-21.3157, -0.027108, -0.022129, -0.025046, 0.11922, -0.24027, 0.29359, -0.21098, 0.082002, -0.012784),
    3: (-24.5555, -0.053018, -0.018954, 0.060928, -0.12953, 0.33157, -0.45761, 0.34496, -0.13822, 0.023957),
    4: (-16.4703, -0.019483, -0.13977, 0.49093, -1.1692, 1.9542, -2.2032, 1.5607, -0.62127, 0.10637),
    5: (72.5496, -0.019678, -0.083889, 0.25202, -0.53235, 0.76831, -0.78851, 0.54791, -0.21502, 0.033866),
    6: (-22.9523, 0.089939, -0.11175, 0.032894, 0.46306, -1.5872, 2.7067, -2.6123, 1.3674, -0.29922),
    7: (99.0, -0.046787, 0.021229, -0.28001, 1.1958, -2.9046, 4.1977, -3.6091, 1.7084, -0.34021),
    8: (-99.0, -0.08639, -0.0095825, -0.0067215, 0.23389, -0.64145, 0.81438, -0.55074, 0.19602, -0.02983),
    9: (-99.0, -0.081072, -0.00035661, 0.0022159, 0.23353, -0.64445, 0.81347, -0.55071, 0.19604, -0.02983),
    10: (-4967.194, -0.063143, -0.023709, 0.029724, 0.054258, -0.11097, 0.08594, -0.033412, 0.0062763, -0.00043546),
    11: (-209.7609, 0.16722, -0.45552, 0.64914, -0.73123, 0.59185, -0.32169, 0.10926, -0.020658, 0.0016462),
    12: (-56.1363, 0.055441, -0.064386, 0.01064, 0.013174, -0.010486, 0.0036569, -0.00069175, 6.8444e-05, -2.7683e-06),
    13: (-1.71, -0.258, 0.15642, -0.077523, 0.030072, -0.0080486, 0.0014005, -0.0001517, 9.3911e-06, -2.5808e-07),
    14: (-5.243, -0.11382, 0.058626, -0.025622, 0.0083623, -0.0019764, 0.00033217, -3.7409e-05, 2.4845e-06, -7.2304e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8373, 0.4302, 1.54),  # 1
    (4.7334, 0.1946, None),
    (5.9592, 0.3931, 1.54),
    (-7.2524, 0.03, None),
    (10.1764, 0.3, 1.66),  # 5
    (2.8815, 0.3183, None),
    (-551.3502, 0.2723, 1.64),
    (30.2473, 0.0667, None),
    (2663.1609, 0.6166, 1.64),
    (-25.1474, 0.2737, None),  # 10
    (5.9495, 0.5618, 1.64),
    (5.8244, 0.1882, None),
    (2.3836, 0.6441, 1.54),
    (1.5234, 0.2599, None),
    (0.0, 0.3, 1.52),  # 15
    (0.0, 0.537, None),  # 16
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
