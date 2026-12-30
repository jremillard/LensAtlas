"""Miniature camera lens, 6 elements, 2.536 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-73.039, 0.040254, -0.0097788, 0.0019013, -0.00024748, 1.9622e-05, -8.516e-07, 1.5285e-08, 0.0, 0.0),
    2: (-29.188, 0.17531, -0.14845, 0.2757, -0.37631, 0.36289, -0.23508, 0.098064, -0.023537, 0.0024063),
    3: (-31.478, -0.092965, 0.65264, -9.0988, 70.331, -332.39, 967.46, -1684.1, 1598.0, -630.91),
    4: (40.267, -0.25733, 0.28633, -0.61207, 1.0963, -1.3381, 1.0772, -0.54665, 0.15953, -0.020399),
    5: (-22.595, -0.022139, -0.011575, -0.023597, 0.058632, -0.044376, 0.017694, -0.003936, 0.00044965, -1.9844e-05),
    6: (39.627, 0.13058, -0.76276, 1.2352, -1.1399, 0.67422, -0.26362, 0.065971, -0.0094681, 0.00058603),
    7: (-86.248, 0.10003, -0.8249, 1.2547, -0.90199, 0.30041, 0.001629, -0.03671, 0.011487, -0.001177),
    8: (-24.914, -0.074266, -0.12039, 0.23687, -0.17228, 0.071442, -0.018437, 0.0029348, -0.0002624, 1.0009e-05),
    9: (-6.2985, -0.018525, 0.016637, -0.019533, 0.010304, -0.002892, 0.00047354, -4.5765e-05, 2.4199e-06, -5.3835e-08),
    10: (5.8767, -0.043147, 0.071726, -0.063693, 0.029526, -0.0081263, 0.0013808, -0.00014246, 8.1533e-06, -1.9746e-07),
    11: (-15.799, -0.088918, -0.068858, 0.088001, -0.044502, 0.01274, -0.0021652, 0.00021232, -1.0859e-05, 2.1756e-07),
    12: (-0.83439, -0.20789, 0.071585, -0.017508, 0.0028574, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.071, 0.595, 1.65),  # 1
    (5.029, 1.186, None),
    (22.339, 1.01, 1.5444),
    (-7.608, 0.148, None),
    (2.641, 1.103, 1.5813),  # 5
    (-10.87, 0.04, None),
    (70.262, 0.337, 1.67),
    (2.738, 0.118, None),
    (1.355, 0.844, 1.5346),
    (6.802, 1.171, None),  # 10
    (2.509, 0.478, 1.64),
    (1.534, 0.28, None),
    (0.0, 0.362, 1.517),
    (0.0, 0.471, None),  # 14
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
