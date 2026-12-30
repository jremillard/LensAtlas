"""Miniature camera lens, 5 elements, 2.594 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.59438, -0.024484, -0.092674, 0.25178, -0.12129, -1.423, 0.95055, 0.62292),
    2: (-10.733, 0.12247, 0.049333, -0.7448, 0.36744, 0.0, 0.0, 0.0),
    4: (-69.812, 0.030512, 0.70926, -2.6557, 2.6078, -0.36613, 0.0, 0.0),
    5: (-7.0797, 0.035603, 0.58922, -1.5388, 0.61206, 2.0862, -3.0173, 1.1085),
    6: (-69.861, -0.16305, 0.15945, -0.058372, 0.30528, 0.70426, -0.7377, -0.12436),
    7: (10.024, -0.14375, 0.019752, -0.20088, 0.24773, 0.51998, -0.70942, 0.8544),
    8: (0.0, 0.012159, -0.0040585, 0.084626, -0.19031, -0.0070072, 0.097479, -0.021318),
    9: (-3.7007, -0.18714, 0.34047, -0.1853, 0.0073434, 0.029942, -0.0029071, -0.0046799),
    10: (63.334, -0.14783, 0.041422, 0.003359, -0.0017533, -8.4807e-05, 0.00010408, -2.4697e-05),
    11: (-6.3354, -0.12611, 0.056202, -0.020779, 0.0035712, -0.00017621, -7.4918e-06, -6.3471e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.626, 0.3477, 1.544),  # 1
    (-3.994, 0.02, None),
    (0.0, 0.02, None),
    (3.1058, 0.2, 1.636),
    (1.1588, 0.2669, None),  # 5
    (6.4798, 0.3011, 1.544),
    (-8.6534, 0.4151, None),
    (-2.606, 0.4632, 1.544),
    (-0.7281, 0.2598, None),
    (24.6712, 0.2771, 1.582),  # 10
    (0.8041, 0.3785, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.2405, None),  # 13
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
