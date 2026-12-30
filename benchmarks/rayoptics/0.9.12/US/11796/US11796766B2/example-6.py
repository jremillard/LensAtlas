"""Miniature camera lens, 7 elements, 4.76 mm, f/1.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, 0.000435661, 0.00794662, -0.0120494, 0.00809778, -0.00267205, 0.000249876, 0.0),
    3: (0.0, -0.0395737, 0.00282931, 0.0120567, -0.0149855, 0.00636641, -0.000950473, 0.0),
    4: (0.0, -0.108053, 0.0155161, 0.0307455, -0.0300313, 0.0124791, -0.00182325, 0.0),
    5: (0.0, -0.0949601, 0.00686141, 0.0323083, -0.0253207, 0.00915446, -0.00104352, 0.0),
    6: (0.0, -0.039431, -0.0184681, 0.00971281, -0.0111743, 0.00588492, -0.000918909, 0.0),
    7: (0.0, -0.0238915, -0.023883, 0.00252203, -0.00195772, 0.00308049, -0.000786913, 0.0),
    8: (-0.631395, 0.072687, -0.0722889, 0.0415706, -0.011105, 0.00196124, -0.000595699, 0.000119044),
    9: (0.0, 0.0681523, -0.0784455, 0.0702456, -0.0353539, 0.0103258, -0.00173158, 0.000140042),
    10: (5.34484, -0.0319876, -0.0249958, 0.0320297, -0.0195562, 0.00577135, -0.0008149, 4.51489e-05),
    11: (0.0, -0.0388509, -0.0152928, 0.0160519, -0.00725964, 0.00163392, -0.000171303, 6.64202e-06),
    12: (-0.927766, 0.0608419, -0.0641421, 0.027662, -0.0099147, 0.00220501, -0.000261909, 1.26923e-05),
    13: (0.0, 0.146101, -0.0842042, 0.0238245, -0.00487384, 0.000658142, -5.52377e-05, 1.94732e-06),
    14: (0.0, -0.0574338, -0.00394004, 0.00794277, -0.00186828, 0.000201977, -1.08369e-05, 2.34039e-07),
    15: (-7.67567, -0.0517823, 0.0142476, -0.0021486, 0.000163861, -5.10399e-06, -1.13326e-08, 2.53578e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.48, None),  # 1
    (2.5106, 0.7282, 1.5445),
    (5.0334, 0.0725, None),
    (3.2143, 0.24, 1.6612),
    (2.6803, 0.3412, None),  # 5
    (4.144, 0.5579, 1.5445),
    (35.6203, 0.4372, None),
    (-1.8938, 0.33, 1.6709),
    (-2.5916, 0.04, None),
    (6.0411, 0.7893, 1.5445),  # 10
    (-88.8888, 0.5085, None),
    (5.2246, 0.4852, 1.5348),
    (-5.6427, 0.4922, None),
    (-8.3712, 0.38, 1.5348),
    (2.0032, 0.2178, None),  # 15
    (0.0, 0.21, 1.563),
    (0.0, 0.5724, None),  # 17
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
