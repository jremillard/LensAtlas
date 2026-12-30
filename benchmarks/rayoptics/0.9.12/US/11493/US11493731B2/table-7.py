"""Miniature camera lens, 6 elements, 4.25 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-4.44e-08, -0.0037669, 0.034483, -0.15494, 0.45018, -0.81869, 0.9373, -0.65297, 0.25311, -0.041865),
    2: (-2.59e-08, -0.040305, 0.32141, -1.0148, 2.2212, -3.3512, 3.452, -2.328, 0.93698, -0.17179),
    3: (-3.78e-07, -0.12807, 0.38777, -1.2449, 2.7981, -4.4043, 4.6579, -3.1263, 1.2085, -0.20656),
    4: (5.104e-07, -0.099363, 0.12451, -0.13488, -0.46594, 2.3616, -4.8466, 5.5083, -3.3759, 0.86361),
    5: (98.9997, 0.0075589, 0.14372, -0.54992, 2.0099, -4.5202, 6.5472, -5.8343, 2.893, -0.61942),
    6: (-98.9954, -0.0020192, -0.080106, 0.77614, -2.9608, 7.1739, -10.76, 9.7178, -4.7666, 0.9545),
    7: (27.975, -0.18873, 0.36031, -2.3627, 8.9388, -21.829, 34.288, -33.5, 18.558, -4.4585),
    8: (78.8237, -0.14275, 0.095201, -0.43489, 0.88026, -1.1293, 0.91131, -0.35962, 0.005432, 0.031792),
    9: (2.5588, -0.0088243, 0.094781, -0.42792, 1.0262, -1.7588, 1.9403, -1.2347, 0.4081, -0.054172),
    10: (-0.9157, 0.044766, -0.071045, 0.22591, -0.41177, 0.43232, -0.26146, 0.09014, -0.016514, 0.0012477),
    11: (-9.3556, -0.016068, -0.027206, 0.016897, -0.0039929, 0.00046976, -2.4081e-05, -2.5006e-07, 7.9255e-08, -2.4254e-09),
    12: (-87.1679, 0.029703, -0.051703, 0.029856, -0.010659, 0.0024681, -0.00037056, 3.4643e-05, -1.8209e-06, 4.0903e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6761, 0.6591, 1.55),  # 1
    (8.8325, 0.04, None),
    (3.5586, 0.2313, 1.67),
    (2.1739, 0.1114, None),
    (10.2148, 0.4087, 1.55),  # 5
    (-11.4757, 0.3106, None),
    (-6.161, 0.3056, 1.67),
    (-10.3352, 0.3254, None),
    (-2.3762, 0.4509, 1.65),
    (-1.586, 0.8974, None),  # 10
    (-2.5757, 0.3355, 1.54),
    (8.185, 0.135, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.4191, None),  # 14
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
