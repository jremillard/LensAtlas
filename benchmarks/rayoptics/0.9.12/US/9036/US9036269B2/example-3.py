"""Miniature camera lens, 5 elements, 0.89 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.045  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    3: (-1.0, 0.352875, -0.1027724, 0.00852589, -0.0004291818, -0.003400936, 0.001629023, 0.0001543706, -5.975998e-05, -1.407886e-05, -3.866936e-06, -1.835094e-06, 1.131884e-06, -6.939696e-08, 5.808784e-08, 4.279327e-09, -6.605801e-09, -9.244114e-10, 3.436345e-10),
    4: (-1.0, 0.785819, -0.5977613, 0.2644539, 0.4285901, -0.08755624, -0.3518754, -0.07407803, 0.09448077, 0.07671916, -0.01406532, 0.01902902, -0.01043651, -0.004890632, -0.008696599, 0.001672175, 0.001439893, 0.002015326, -0.0009555031),
    5: (-1.0, 0.3624675, -0.4462824, 0.4044869, 0.08187106, -0.4255482, 0.32644, -0.1138905, 0.0379299, -0.03467486, 0.01060082, -0.006623064, 0.00632298, 0.004793065, 0.001562045, -0.003363745, -0.0002253217, -0.0007604448, 0.0006223962),
    6: (-1.0, -0.07577756, 0.4075845, -0.419486, -0.03787963, 0.6991522, -0.4382556, -0.06431617, -0.2200397, 0.3757396, 0.9848795, -1.963793, 1.010611, -0.4590771, 0.5269904, -1.114633, 0.3013455, 1.500243, -0.9165478),
    8: (-1.0, -0.1519224, 1.415819, -7.73969, 27.67716, -61.57586, 120.3542, -391.9358, 786.5038, 1164.389, -8645.452, 14104.03, -5240.31, 5941.697, -39093.21, 18367.72, 101238.2, -148106.2, 60101.84),
    9: (-1.0, 0.03387135, -0.05282771, 1.909825, -4.023987, 1.880916, 1.080773, 1.690765, -2.159752, -5.73775, 7.939014, -2.149209, -0.09249844, -0.1144137, 0.09036724, -1.148644, 1.28134, -0.3542013, -0.01377516),
    10: (-1.0, 0.08350297, -0.6337962, 2.902839, -4.563562, 2.089935, 0.7648836, 0.9986478, -0.923803, -5.998119, 8.026614, -1.893462, -0.01817119, -0.770464, -0.05816305, -0.6025709, 1.075507, -0.3701229, 0.01927957),
    11: (-1.0, 0.04663454, -0.676997, 2.445728, -4.164501, 2.189921, 1.028038, 1.270538, -1.789935, -5.796278, 7.825187, -1.792557, -0.005863436, -0.7573736, 0.08208472, -0.4762212, 0.8865069, -0.342146, 0.01626847),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.751, 1.373, 1.7725),  # 1
    (3.926, 2.881, None),
    (-1.193, 1.079, 1.53391),
    (-6.7, 0.435, None),
    (3.373, 1.952, 1.61399),  # 5
    (-26.519, 0.3, None),
    (0.0, 0.049, None),
    (9.686, 1.434, 1.53391),
    (-0.665, 0.078, None),
    (-0.736, 0.441, 1.61399),  # 10
    (-1.271, 2.003621, None),  # 11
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
