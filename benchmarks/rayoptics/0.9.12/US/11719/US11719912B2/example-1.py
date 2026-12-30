"""Miniature camera lens, 6 elements, 2.11 mm, f/2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (44.5047, 0.035048, -0.012905, 0.0031839, -0.00052002, 5.2429e-05, -2.9434e-06, 7.0115e-08),
    2: (-0.4597, 0.062777, -0.00078676, -0.0092155, 0.0030238, 0.0030308, -0.0015554, 0.00012463),
    3: (7.2852, -0.023075, -0.0039186, -0.001734, 0.0085768, -0.00984, 0.0046221, -0.00077201),
    4: (-80.0, -0.10782, 0.10276, 0.86634, -4.4512, 10.378, -11.785, 5.3677),
    5: (-1.8303, -0.11895, 0.26638, -0.34848, 0.39127, -0.35368, 0.46942, -0.26054),
    6: (-3.712, -0.21563, 0.039258, 0.40955, -1.5044, 3.1349, -3.3362, 1.5106),
    7: (-60.8933, -0.4004, 0.15796, -0.28202, 1.5964, -2.7109, 1.9395, -0.49026),
    8: (-21.8775, -0.10579, -0.0051426, -0.033778, 0.4015, -0.53514, 0.2806, -0.053906),
    9: (-38.0669, 0.074032, -0.12589, -0.022274, 0.22653, -0.22263, 0.089768, -0.013424),
    10: (-2.5617, -0.080648, 0.10508, -0.10734, 0.082725, -0.050856, 0.020022, -0.0030854),
    11: (-11.7617, -0.095449, -0.1158, 0.15747, -0.099573, 0.034409, -0.0060191, 0.00041645),
    12: (-2.752, -0.14087, 0.069392, -0.02385, 0.0053953, -0.0007814, 6.5227e-05, -2.3868e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (29.7465, 0.7407, 1.54),  # 1
    (1.7013, 1.2105, None),
    (5.8382, 1.45, 1.65),
    (7.8946, 0.1101, None),
    (1.7204, 0.7486, 1.55),  # 5
    (-3.2586, 0.2234, None),
    (-8.2824, 0.41, 1.67),
    (5.8339, 0.0872, None),
    (-85.65, 0.8745, 1.55),
    (-1.8722, 0.5937, None),  # 10
    (1.7621, 0.5028, 1.54),
    (1.041, 0.6065, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.4, None),  # 14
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
