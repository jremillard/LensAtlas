"""Miniature camera lens, 7 elements, 3.917 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.49, -0.0054592, 0.029514, -0.096922, 0.17416, -0.1781, 0.096217, -0.020947),
    2: (11.542, -0.16025, 0.13352, -0.0055015, -0.19064, 0.2227, -0.11959, 0.015146),
    3: (13.921, -0.24527, 0.23188, -0.041813, -0.30223, 0.30681, -0.11016, -0.01001),
    4: (6.967, -0.19489, 0.16256, -0.030994, -0.066929, -0.36832, 0.63898, -0.32006),
    5: (42.949, -0.075005, -0.030398, 0.30133, -1.3819, 2.517, -2.2131, 0.76396),
    6: (0.0, -0.058065, -0.035338, -0.0074579, -0.0033191, -0.0031528, -0.0029626, 0.014396),
    7: (0.0, -0.0030334, -0.0070884, 0.0018729, 0.0051827, 0.00058933, 0.0026052, -0.0016109),
    8: (47.922, -0.10125, 0.12494, -0.15272, 0.0030424, 0.16725, -0.15868, 0.050128),
    9: (6.47, -0.28764, 0.26214, -0.37819, 0.31776, -0.25538, 0.14611, -0.042047),
    10: (-104.63, -0.21512, 0.022632, 0.19738, -0.33877, 0.26529, -0.10116, 0.013821),
    11: (56.431, -0.03765, -0.111, 0.14147, -0.12407, 0.063542, -0.0175, 0.0017069),
    12: (-99.312, 0.053715, -0.0050171, -0.046652, 0.029719, -0.0080476, 0.0010577, -5.4406e-05),
    13: (3.4486, -0.24416, 0.19549, -0.089296, 0.025473, -0.0043188, 0.00039674, -1.4974e-05),
    14: (-26.819, -0.15214, 0.099373, -0.046019, 0.012937, -0.0021029, 0.00018203, -6.4124e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.786, 0.61, 1.5435),  # 1
    (3.841, 0.127, None),
    (3.977, 0.196, 2.141),
    (2.843, 0.218, None),
    (7.101, 0.251, 1.5435),  # 5
    (-5.446, 0.082, None),
    (30.884, 0.469, 1.5435),
    (-8.268, 0.362, None),
    (3.345, 0.24, 1.6355),
    (5.448, 0.271, None),  # 10
    (-10.448, 0.17, 1.847),
    (-5.018, 0.397, None),
    (-7.040943007, 0.418, 2.0754),
    (2.263877323, 0.3, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.242, None),  # 16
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
