"""Telephoto lens, 6 elements, 5.37 mm, f/1.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.4903, 0.036125, 0.003258, -0.01239, 0.022547, -0.0241, 0.016305, -0.00683, 0.001618, -0.00017),
    2: (-0.8711, -0.03142, 0.028927, -0.00964, -0.01374, 0.029426, -0.02799, 0.015044, -0.00435, 0.000518),
    3: (-16.7866, -0.03748, 0.039332, -0.01104, -0.01933, 0.043941, -0.04566, 0.027334, -0.00885, 0.001196),
    4: (-6.6978, 0.001371, 0.013346, 0.036353, -0.13809, 0.27746, -0.33742, 0.24986, -0.10327, 0.018456),
    5: (-46.5727, -0.04405, -0.04639, 0.19454, -0.60508, 1.1347, -1.3213, 0.9293, -0.36156, 0.059969),
    6: (32.4287, -0.08902, 0.009171, 0.056244, -0.14567, 0.20132, -0.18655, 0.10791, -0.03423, 0.004544),
    7: (-99.0, -0.12677, 0.04209, 0.014141, -0.03095, 0.031016, -0.03693, 0.026724, -0.00909, 0.001158),
    8: (50.0, -0.0917, 0.026423, -0.00168, 0.008867, -0.01705, 0.011435, -0.00384, 0.00069, -5.4e-05),
    9: (-65.335, -0.02333, -0.01808, 0.012256, -0.00845, 0.005533, -0.00246, 0.000632, -8.3e-05, 4.32e-06),
    10: (-4.5926, 0.000993, -0.01651, 0.006531, -0.00193, 0.00077, -0.00022, 3.46e-05, -2.7e-06, 8.52e-08),
    11: (0.0336, -0.06394, 0.011903, 0.002266, -0.00109, 0.000179, -1.6e-05, 8.7e-07, -2.6e-08, 3.24e-10),
    12: (-11.2714, -0.04074, 0.010061, -0.00173, 0.000227, -2.5e-05, 2.24e-06, -1.4e-07, 4.74e-09, -7.1e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0559, 0.8822, 1.55),  # 1
    (11.78, 0.0796, None),
    (9.2387, 0.4124, 1.68),
    (4.0253, 0.4524, None),
    (-18.5484, 0.4045, 1.55),  # 5
    (-20.2586, 0.1291, None),
    (-473.913, 0.3356, 1.67),
    (-263.557, 0.5923, None),
    (22.6495, 0.7204, 1.55),
    (-3.7501, 0.9501, None),  # 10
    (-5.0396, 0.4927, 1.54),
    (3.2209, 0.4758, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.1434, None),  # 14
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
