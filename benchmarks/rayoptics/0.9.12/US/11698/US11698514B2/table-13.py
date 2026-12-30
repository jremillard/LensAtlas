"""Miniature camera lens, 6 elements, 5.99 mm, f/2.19. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.309, 0.012064, -0.023066, 0.075528, -0.12074, 0.11723, -0.068011, 0.022406, -0.0034885, 9.2461e-05),
    2: (24.138, -0.018586, 0.17122, -0.40224, 0.67915, -0.84238, 0.71215, -0.38216, 0.11655, -0.015278),
    3: (-38.9364, -0.10213, 0.33903, -0.57088, 0.59634, -0.37577, 0.11601, 0.0058059, -0.014069, 0.0027139),
    4: (-68.5657, 0.017436, 0.11608, -0.52045, 1.6002, -3.3622, 4.4298, -3.4659, 1.4664, -0.2588),
    5: (-18.0815, -0.099404, 0.14704, -0.9873, 4.4286, -15.44, 33.019, -42.243, 29.58, -8.6886),
    6: (-66.744, -0.5232, 2.7086, -9.9999, 27.096, -52.412, 68.873, -58.648, 29.191, -6.4039),
    7: (-62.2993, -0.40376, 1.6583, -5.2381, 12.769, -21.662, 25.11, -19.885, 9.8057, -2.2167),
    8: (-11.704, -0.26585, 0.68727, -1.7255, 3.9107, -6.1224, 6.4944, -4.5461, 1.8837, -0.34487),
    9: (0.0, -0.0036387, -0.050244, 0.14338, -0.27238, 0.33637, -0.24255, 0.099292, -0.021492, 0.0019156),
    10: (0.0, 0.010297, -0.0094899, 0.015875, -0.031458, 0.032716, -0.017649, 0.0049627, -0.00066777, 3.1063e-05),
    11: (5.1088, -0.088299, 0.072275, -0.036305, 0.010838, -0.00085299, -0.00080173, 0.00034491, -5.5916e-05, 3.3106e-06),
    12: (0.0, -0.13377, 0.10832, -0.090773, 0.060064, -0.028263, 0.0088736, -0.0017581, 0.00019701, -9.357e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5531, 1.1442, 1.55),  # 1
    (-10.9986, 0.1104, None),
    (-8.3527, 0.24, 1.67),
    (4.0748, 0.5984, None),
    (-5.717, 0.2941, 1.67),  # 5
    (-2.5544, 0.0667, None),
    (-4.5801, 0.24, 1.55),
    (5.6005, 0.6264, None),
    (-8.0695, 0.2898, 1.55),
    (-19.9501, 0.6051, None),  # 10
    (-11.1327, 0.5117, 1.64),
    (23.4816, 0.0607, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.5425, None),  # 14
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
