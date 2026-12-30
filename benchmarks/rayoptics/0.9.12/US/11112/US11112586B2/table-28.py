"""Miniature camera lens, 7 elements, 4.50 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0919, -0.013103, 0.020408, -0.062914, 0.090961, -0.082002, 0.044169, -0.013807, 0.0022898, -0.00015372),
    2: (-25.1072, 0.01193, -0.081787, 0.25607, -0.51538, 0.62343, -0.45403, 0.19782, -0.048028, 0.0050379),
    3: (17.6087, 0.026191, -0.079284, 0.23407, -0.47785, 0.58238, -0.4216, 0.18149, -0.044039, 0.0047659),
    4: (-90.1696, -0.070905, 0.16896, -0.27483, 0.21876, 0.0029571, -0.1635, 0.13993, -0.051566, 0.0074704),
    6: (-0.7739, -0.1469, 0.1755, -0.25455, 0.27854, -0.12981, -0.049395, 0.085499, -0.03543, 0.0047332),
    7: (0.5758, -0.056085, -0.099681, 0.63047, -2.0481, 4.1403, -5.199, 3.8995, -1.5859, 0.26628),
    8: (68.4123, 0.023075, 0.019413, -0.19616, 0.67841, -1.4503, 1.9846, -1.7026, 0.84981, -0.18692),
    9: (99.0, 0.0038178, -0.033048, 0.26599, -1.1765, 2.9134, -4.3236, 3.826, -1.8636, 0.38958),
    10: (6.9778, -0.064389, -0.071921, 0.25052, -0.74894, 1.342, -1.5967, 1.1829, -0.50319, 0.094492),
    11: (85.8091, -0.071028, -0.0075252, -0.023805, 0.11819, -0.24642, 0.26699, -0.16212, 0.051929, -0.006605),
    12: (99.0, -0.038872, -0.03813, -0.031598, 0.13043, -0.20655, 0.17914, -0.090838, 0.025132, -0.0028748),
    13: (2.8984, 0.022168, -0.048927, 0.039465, -0.030572, 0.017944, -0.0072925, 0.0019508, -0.00030312, 2.0276e-05),
    14: (-0.0426, -0.080499, 0.039439, -0.01011, 0.0021359, -0.00036344, 4.3727e-05, -3.3456e-06, 1.4435e-07, -2.6617e-09),
    15: (-0.0209, -0.10904, 0.047578, -0.016939, 0.0042628, -0.00073394, 8.2834e-05, -5.7697e-06, 2.2338e-07, -3.6751e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9409, 0.7007, 1.55),  # 1
    (7.1433, 0.0343, None),
    (8.6489, 0.3965, 1.55),
    (12.0636, 0.1058, None),
    (0.0, -0.0758, None),  # 5
    (3.1517, 0.235, 1.67),
    (2.2375, 0.1513, None),
    (9.4439, 0.4126, 1.54),
    (-24.7867, 0.3166, None),
    (-7.9396, 0.4314, 1.67),  # 10
    (-12.656, 0.2925, None),
    (-196.7229, 0.4922, 1.65),
    (-5.2949, 0.8572, None),
    (-4.1616, 0.3691, 1.54),
    (3.4316, 0.2839, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.1867, None),  # 17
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
