"""Miniature camera lens, 6 elements, 3.89 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-2.2162, 0.076097, -0.0041288, 0.011765, -0.040024, 0.055975, -0.040403, 0.0071401),
    2: (-10.665, -0.12097, 0.16125, -0.19077, 0.2314, -0.27208, 0.18039, -0.048164),
    3: (-24.8576, -0.16484, 0.3367, -0.30438, 0.27217, -0.30092, 0.25561, -0.084041),
    4: (-39.9774, -0.015744, 0.21635, -0.16109, 0.074905, 0.14008, -0.26768, 0.20708),
    5: (-1.7, -0.18697, 0.040187, -0.13563, 0.31726, -0.40679, 0.24225, 0.0038795),
    6: (-64.2853, -0.15224, 0.023732, -0.15605, 0.26391, -0.20808, 0.084998, -0.0063458),
    7: (-69.9, 0.01641, 0.0058831, -0.10767, 0.099776, -0.043953, 0.0097151, -0.00084653),
    8: (-5.9319, 0.01138, 0.014236, 0.0065955, -0.011463, 0.0039781, -0.00056013, 2.8756e-05),
    9: (-1.7, -0.041037, -0.044802, 0.065451, -0.038033, 0.011575, -0.0017612, 0.00010546),
    10: (-1.7, -0.075611, 0.014226, 0.0069872, -0.0058613, 0.0018769, -0.00027995, 1.5725e-05),
    11: (-2.04, -0.06769, 0.013466, 0.015191, -0.0081489, 0.0017335, -0.00017544, 6.8763e-06),
    12: (-8.8101, -0.080559, 0.039931, -0.014768, 0.0036056, -0.00055786, 4.7955e-05, -1.6877e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5189, 0.7033, 1.55),  # 1
    (8.8533, 0.0902, None),
    (17.3896, 0.2615, 1.67),
    (4.2606, 0.3723, None),
    (17.2337, 0.3866, 1.55),  # 5
    (19.7788, 0.352, None),
    (-12.2956, 0.5654, 1.55),
    (-1.6084, 0.0489, None),
    (-20.6867, 0.4193, 1.65),
    (-2814.2864, 0.1853, None),  # 10
    (-4.3705, 0.33, 1.54),
    (2.3402, 0.2714, None),
    (0.0, 0.4267, 1.52),
    (0.0, 0.3371, None),  # 14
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
