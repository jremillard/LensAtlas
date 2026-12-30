"""Wide-angle lens, 6 elements, 1.57 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.078  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-39.5805, 0.17882, -0.15568, 0.099603, -0.043894, 0.013344, -0.0027363, 0.00036005, -2.7365e-05, 9.129e-07),
    2: (6.3252, 0.62145, -1.4902, 3.8822, -7.8049, 10.736, -9.6043, 5.346, -1.6781, 0.22671),
    3: (0.2993, -0.0064229, -0.11864, 0.44024, -1.1363, 1.9715, -2.1396, 1.3571, -0.46035, 0.06452),
    4: (0.5926, 0.070353, -0.0027441, -0.316, 4.5525, -22.422, 54.673, -72.031, 49.083, -13.605),
    6: (-3.201, 0.043433, -1.4375, 26.4, -297.58, 2024.8, -8526.7, 21658.0, -30400.0, 18052.0),
    7: (5.2047, -0.36925, 0.80492, -4.6203, 19.045, -57.295, 115.9, -149.89, 111.64, -36.717),
    8: (-3.1463, -0.55686, 0.65177, -6.1867, 31.216, -94.687, 175.07, -193.48, 116.39, -28.777),
    9: (0.2854, 0.178, -1.7695, 4.3433, -6.7432, 6.9952, -4.584, 1.7076, -0.26919, -0.0019422),
    10: (-99.0, 0.39066, -1.3173, 2.4641, -2.9649, 2.3661, -1.2358, 0.40249, -0.073704, 0.0057741),
    11: (1.3332, -0.26494, 0.63517, -1.0854, 1.4495, -1.3506, 0.83429, -0.32333, 0.070654, -0.0066074),
    12: (-4.3644, -0.021034, -0.48737, 0.84179, -0.83628, 0.51847, -0.20126, 0.047202, -0.0060815, 0.00032941),
    13: (-1.6075, -0.4263, 0.33511, -0.1722, 0.052861, -0.0083431, 6.6264e-05, 0.00020426, -3.0853e-05, 1.495e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.153, 0.3101, 1.55),  # 1
    (3.5027, 0.6467, None),
    (1.622, 0.7305, 1.68),
    (2.0285, 0.4727, None),
    (0.0, 0.01, None),  # 5
    (2.328, 0.8887, 1.55),
    (-2.6614, 0.1932, None),
    (5.6972, 0.2, 1.68),
    (6.4438, 0.0349, None),
    (64.3966, 0.4993, 1.55),  # 10
    (-3.7574, 0.6783, None),
    (0.9317, 0.4412, 1.55),
    (0.7952, 0.4556, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.1911, None),  # 15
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
