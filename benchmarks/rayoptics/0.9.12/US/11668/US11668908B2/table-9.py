"""Miniature camera lens, 6 elements, 5.38 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.4615, 0.036681, 0.000593, -0.00367, 0.00725, -0.00735, 0.004808, -0.00203, 0.000504, -5.9e-05),
    2: (-5.3507, -0.04715, 0.064183, -0.05507, 0.027683, 0.001438, -0.01354, 0.009302, -0.00279, 0.000317),
    3: (-18.5105, -0.04392, 0.060817, -0.04435, 0.013858, 0.017006, -0.02593, 0.015887, -0.00477, 0.000572),
    4: (-6.143, 0.00621, 0.016447, -0.0055, -0.02809, 0.11017, -0.18106, 0.16253, -0.07681, 0.015189),
    5: (-77.8887, -0.04252, -0.0422, 0.16, -0.48055, 0.87286, -0.99231, 0.68634, -0.26432, 0.043711),
    6: (-42.1714, -0.08621, 0.033396, -0.02892, 0.012038, 0.00365, -0.02091, 0.021199, -0.00896, 0.001443),
    7: (-99.0, -0.13032, 0.070386, -0.04767, 0.056543, -0.06542, 0.040926, -0.01377, 0.00266, -0.00027),
    8: (-99.0, -0.10209, 0.04397, -0.01862, 0.017965, -0.01902, 0.011227, -0.00371, 0.000693, -5.8e-05),
    9: (-96.7271, -0.02457, -0.02054, 0.017926, -0.01318, 0.00776, -0.00309, 0.00073, -9.1e-05, 4.51e-06),
    10: (-4.2342, -0.00031, -0.01833, 0.008784, -0.0031, 0.001132, -0.00029, 4.19e-05, -3.1e-06, 9.24e-08),
    11: (0.0196, -0.08151, 0.024938, -0.00243, -3.1e-05, 2.26e-05, -1.1e-06, -4.9e-08, 6.02e-09, -1.5e-10),
    12: (-15.4098, -0.04388, 0.012668, -0.00269, 0.000458, -6.2e-05, 6.07e-06, -3.8e-07, 1.35e-08, -2e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0523, 0.897, 1.55),  # 1
    (10.7547, 0.035, None),
    (8.4315, 0.4313, 1.68),
    (4.0972, 0.4811, None),
    (-16.5347, 0.4093, 1.55),  # 5
    (-15.1661, 0.1607, None),
    (-31.6432, 0.3484, 1.67),
    (-188.0, 0.5503, None),
    (14.1596, 0.675, 1.55),
    (-3.9391, 0.9544, None),  # 10
    (-4.7298, 0.4949, 1.54),
    (3.1634, 0.4673, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.1348, None),  # 14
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
