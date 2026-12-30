"""Miniature camera lens, 5 elements, 4.223 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.5834651, 0.32547709, -0.20038066, 0.17493514, 0.002889443, -0.040472185, -0.014123772),
    2: (-10.9999999, 0.1155631, -0.11800061, 0.19502211, -0.21917177, 0.054276034, 0.072448688),
    3: (9.000009, 0.10214117, 0.0086334344, 0.16781966, -0.72170034, 1.1090218, -0.47040018),
    4: (5.1462571, 0.050384416, 0.08607451, 0.11535305, -0.22448733, 0.42795655, -0.11980721),
    6: (-8.4688161, -0.060924783, -0.34808301, 1.0017378, -1.1765243, 0.12545861, 0.0),
    7: (6.7141057, 0.085525493, -0.058922931, 0.14628487, -0.046052648, 0.010151858, 0.0),
    8: (-9.668081, -0.070454064, 0.03293156, -0.19684875, 0.2156418, -0.11221968, 0.017341508),
    9: (-9.0555481, -0.0052378276, 0.023116142, -0.068410034, 0.041478876, -0.010538487, 0.00022582234),
    10: (-11.000009, 0.002321345, -0.0405356, 0.032813761, -0.011722602, 0.0018878066, -0.00011159067),
    11: (-11.000009, -0.07520522, 0.035005779, -0.014644382, 0.0040560402, -0.00065349175, 4.1551653e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.20773, 0.594, 1.5434),  # 1
    (-11.58874, 0.029, None),
    (-10.67454, 0.2, 1.63551),
    (4.42919, 0.066, None),
    (0.0, 0.332, None),  # 5
    (-2.70699, 0.651, 1.63551),
    (-3.10098, 0.353, None),
    (-1.60063, 0.441, 1.5434),
    (-1.59271, 0.727, None),
    (-8.64197, 0.266, 1.5434),  # 10
    (2.3898, 0.3, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.15, None),  # 13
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
