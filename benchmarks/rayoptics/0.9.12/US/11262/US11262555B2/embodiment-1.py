"""Miniature camera lens, 7 elements, 5.615 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.09438, -0.00059022, 0.0066007, -0.011584, 0.012145, -0.0077666, 0.0030973, -0.00074662, 9.8697e-05, -5.4126e-06),
    2: (-17.952, -0.083972, 0.16142, -0.19927, 0.17096, -0.10096, 0.039975, -0.010092, 0.0014641, -9.2625e-05),
    3: (-15.701, -0.083965, 0.14821, -0.17031, 0.13795, -0.077507, 0.02933, -0.0070859, 0.00098528, -5.9718e-05),
    4: (-4.6211, -0.033501, 0.036411, -0.0035014, -0.033946, 0.04606, -0.031029, 0.01193, -0.0024924, 0.00022093),
    5: (-30.0, -0.038985, -0.0090311, 0.029748, -0.060982, 0.065758, -0.042657, 0.016414, -0.0034409, 0.00030405),
    6: (-0.5131, -0.024804, -0.05362, 0.079546, -0.071811, 0.043544, -0.018124, 0.0049454, -0.00078288, 5.398e-05),
    7: (27.617, 0.004641, -0.062347, 0.073953, -0.046582, 0.018212, -0.0045112, 0.00069133, -5.9964e-05, 2.2544e-06),
    8: (30.0, -0.0037395, -0.01788, 0.011234, -0.0055286, 0.0024813, -0.00074738, 0.00012596, -9.7906e-06, 2.1495e-07),
    9: (11.739, -0.016298, 0.013173, -0.012662, 0.0065501, -0.002381, 0.00058929, -9.1162e-05, 7.7813e-06, -2.757e-07),
    10: (6.2901, -0.093511, 0.053368, -0.022899, 0.0071833, -0.0017813, 0.00033565, -4.2043e-05, 2.9811e-06, -8.9296e-08),
    11: (-3.3332, -0.015821, 0.0039499, -0.0058262, 0.0022034, -0.00043443, 4.7478e-05, -2.5256e-06, 3.5239e-08, 1.0778e-09),
    12: (1.9098, 0.067522, -0.037827, 0.009078, -0.0012958, 0.00010526, -3.062e-06, -2.0489e-07, 1.9545e-08, -4.6218e-10),
    13: (-18.896, -0.051994, 0.015675, -0.003326, 0.00057903, -7.1287e-05, 5.6702e-06, -2.7528e-07, 7.4026e-09, -8.4329e-11),
    14: (-14.089, -0.030745, 0.0079389, -0.0016758, 0.00023649, -2.1014e-05, 1.0941e-06, -2.7338e-08, 6.1593e-11, 6.9761e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.659, 0.967, 1.5444),  # 1
    (12.799, 0.06, None),
    (3.452, 0.25, 1.67),
    (2.603, 0.787, None),
    (-307.003, 0.32, 1.67),  # 5
    (11.419, 0.048, None),
    (15.802, 0.788, 1.5444),
    (-15.285, 0.322, None),
    (9.93, 0.464, 1.5801),
    (7.762, 0.26, None),  # 10
    (2.307, 0.548, 1.5444),
    (9.304, 0.993, None),
    (-5.547, 0.424, 1.5359),
    (3.719, 0.323, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.39, None),  # 16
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
