"""Miniature camera lens, 6 elements, 4.754 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.27157, 0.0039175, 0.0063638, -0.013697, 0.025113, -0.029388, 0.021977, -0.010174, 0.002659, -0.00030691),
    3: (12.491, -0.034572, 0.0033043, 0.026891, -0.08139, 0.12086, -0.10548, 0.053925, -0.014988, 0.0017424),
    4: (11.703, -0.072713, 0.024244, -0.021859, 0.091397, -0.19528, 0.23018, -0.15648, 0.05742, -0.0088787),
    5: (6.29, -0.056072, 0.046068, -0.18241, 0.64339, -1.2789, 1.5086, -1.047, 0.3916, -0.062034),
    6: (70.184, -0.046658, 0.039825, -0.17523, 0.31411, -0.36384, 0.24668, -0.07866, 0.00464, 0.0044035),
    7: (62.898, -0.11241, 0.081077, -0.045446, -0.12846, 0.25491, -0.22525, 0.11657, -0.034226, 0.0043801),
    8: (-51.689, -0.15418, 0.078907, -0.010288, -0.039723, -0.01967, 0.08403, -0.061833, 0.018786, -0.002126),
    9: (-96.387, -0.051314, -0.11309, 0.23863, -0.28963, 0.18402, -0.074649, 0.017628, -0.0022464, 0.00011985),
    10: (-93.011, 0.040608, -0.077681, 0.0822, -0.059582, 0.027765, -0.0082795, 0.0015003, -0.00014816, 6.07e-06),
    11: (-2.3071, 0.073035, -0.060279, 0.046018, -0.020373, 0.0050338, -0.00073038, 6.1032e-05, -2.7049e-06, 5.0036e-08),
    12: (0.1047, -0.11836, 0.044765, -0.0062806, 0.00038472, -1.0569e-05, 1.2557e-05, -1.8145e-06, 1.1702e-07, -2.8708e-09),
    13: (-9.8866, -0.080703, 0.039553, -0.014935, 0.0040219, -0.00073232, 9.2067e-05, -6.9035e-06, 2.866e-07, -3.0174e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.628, None),  # 1
    (1.887, 0.84, 1.5267),
    (5.991, 0.185, None),
    (4.801, 0.28, 1.67),
    (3.517, 0.418, None),  # 5
    (70.648, 0.437, 1.5444),
    (21.926, 0.15, None),
    (5.331, 0.36, 1.6153),
    (4.759, 0.364, None),
    (6.52, 0.779, 1.5346),  # 10
    (-2.252, 0.38, None),
    (-4.685, 0.48, 1.5444),
    (2.04, 0.405, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.402, None),  # 15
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
