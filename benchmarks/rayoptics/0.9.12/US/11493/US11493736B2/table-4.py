"""Miniature camera lens, 7 elements, 3.75 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.0, -0.051036, 0.09918, -0.06304, 0.02453, -0.0015577, -0.0011688, 0.0, 0.0),
    2: (0.0, -0.12473, -0.057649, 0.29558, -0.29699, 0.14898, -0.031532, 0.0, 0.0),
    3: (0.0, 0.079496, -0.17292, 0.082352, -0.026336, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.38552, -0.42695, 0.062989, 0.11083, -0.061769, 0.010713, 0.0, 0.0),
    5: (-10.9487, 0.29971, -1.0935, 1.5397, -1.2362, 0.53453, -0.083947, 0.0, 0.0),
    6: (-3.4268, -0.13346, 0.46192, -2.0273, 3.5591, -3.011, 1.044, 0.0, 0.0),
    7: (6.948, 0.16397, 0.11069, -0.24322, -0.81796, 2.3942, -1.7274, 0.0, 0.0),
    8: (-99.0, 0.083266, 0.021246, 0.33883, -0.81247, 1.6203, -1.7587, 0.0, 0.0),
    9: (2.9797, 0.061094, -0.052991, 0.79953, -2.272, 3.3349, -1.9439, 0.0, 0.0),
    10: (2.8282, -0.50775, 2.4787, -6.2702, 10.089, -9.019, 3.3221, 0.0, 0.0),
    11: (18.8888, -0.73717, 3.2602, -8.9629, 17.058, -20.623, 15.094, -6.3443, 1.2376),
    12: (-0.2742, -0.063245, -0.066564, 0.74066, -1.9625, 2.9579, -2.4073, 0.98307, -0.15935),
    13: (-3.2027, -0.36365, 0.23054, -0.12014, 0.050059, -0.01373, 0.0022569, -0.00020171, 7.5435e-06),
    14: (-5.347, -0.17883, 0.10934, -0.053095, 0.01687, -0.0033629, 0.00038919, -2.1884e-05, 3.5628e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.0301, 0.21, 1.54),  # 1
    (2.7831, 0.01, None),
    (1.7513, 0.365, 1.55),
    (47.954, 0.01, None),
    (1.3317, 0.21, 1.67),  # 5
    (1.0339, 0.0759, None),
    (2.7352, 0.3272, 1.54),
    (288.7268, 0.3835, None),
    (-1.7016, 0.27, 1.67),
    (-2.4108, 0.011, None),  # 10
    (-4.64, 0.423, 1.55),
    (-1.9398, 0.9645, None),
    (2.778, 0.42, 1.54),
    (1.3009, 0.4046, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.4053, None),  # 16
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
