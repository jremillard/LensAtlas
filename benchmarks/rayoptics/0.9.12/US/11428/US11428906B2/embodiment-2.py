"""Miniature camera lens, 7 elements, 6.757 mm, f/1.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0020354, -0.0035425, 0.016365, -0.0296, 0.030539, -0.019174, 0.0074833, -0.0017781, 0.00023575, -1.344e-05),
    2: (0.29337, 0.015771, -0.052765, 0.082207, -0.075372, 0.042924, -0.015381, 0.0033743, -0.00041409, 2.1708e-05),
    3: (-0.42288, 0.019812, -0.054872, 0.093508, -0.093166, 0.057793, -0.022523, 0.0053729, -0.00071623, 4.0793e-05),
    4: (-0.045931, 0.023061, -0.051037, 0.11883, -0.1582, 0.13032, -0.066785, 0.020779, -0.0035885, 0.00026478),
    5: (9.5873, -0.000943, -0.072902, 0.13951, -0.16571, 0.12357, -0.058506, 0.017102, -0.0028063, 0.00019791),
    6: (-10.0, -0.0027697, -0.056335, 0.094467, -0.10318, 0.072585, -0.032737, 0.0091358, -0.0014255, 9.4732e-05),
    7: (2.4672, 0.0062318, -0.03595, 0.037248, -0.02476, 0.010688, -0.0030344, 0.00056075, -6.1253e-05, 2.9659e-06),
    8: (-10.0, -0.0064785, -0.0092946, 0.0058797, -0.0035284, 0.0017859, -0.00062346, 0.00013213, -1.5194e-05, 7.3109e-07),
    9: (0.16108, -0.024513, 0.015319, -0.008516, 0.00235, -0.00032642, 9.2221e-06, 4.0228e-06, -5.9685e-07, 2.7298e-08),
    10: (0.045558, -0.066176, 0.025058, -0.004893, -0.00076832, 0.0006025, -0.000131, 1.4349e-05, -8.0965e-07, 1.8788e-08),
    11: (-1.2879, -0.019628, -0.016158, 0.01002, -0.0027142, 0.00030473, 7.9273e-07, -3.2859e-06, 2.7734e-07, -7.4489e-09),
    12: (-0.053483, 0.03209, -0.037498, 0.017023, -0.0046201, 0.0007581, -7.5711e-05, 4.5094e-06, -1.4737e-07, 2.0348e-09),
    13: (0.004263, -0.041255, 0.0019774, 0.0012324, -0.00025279, 2.4134e-05, -1.3586e-06, 4.6468e-08, -9.0058e-10, 7.6316e-12),
    14: (-0.45253, -0.04749, 0.0089156, -0.0013247, 0.00013764, -9.1353e-06, 3.4864e-07, -6.1622e-09, 4.3812e-12, 8.8248e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.598, 0.986, 1.545),  # 1
    (11.858, 0.04, None),
    (10.646, 0.429, 1.67),
    (5.076, 0.752, None),
    (75.383, 0.241, 1.67),  # 5
    (21.595, 0.158, None),
    (31.223, 0.71, 1.545),
    (-34.815, 0.55, None),
    (7.314, 0.406, 1.5661),
    (4.912, 0.322, None),  # 10
    (2.69, 0.513, 1.545),
    (8.023, 1.135, None),
    (-9.153, 0.614, 1.5346),
    (4.333, 0.305, None),
    (0.0, 0.21, 1.5163),  # 15
    (0.0, 0.52, None),  # 16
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
