"""Miniature camera lens, 8 elements, 1.02 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.051  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    5: (-5.960784, 0.01249599, -0.005952794, 0.001086199, -0.0001221866, 7.985729e-06, -2.14679e-07, 0.0),
    6: (-1.035341, 0.01308319, -0.003133746, -0.01020466, 0.005187253, -0.00106515, 8.692665e-05, 0.0),
    7: (-4.367624, -0.002293821, -0.001655341, 0.0008465282, -0.0001513399, 9.05609e-06, 0.0, 0.0),
    8: (-4.055733, 0.005462141, 0.000720322, -0.0007252394, -3.271813e-05, 0.0, 0.0, 0.0),
    10: (-6.123601, -0.01461753, -0.3222554, 0.8933616, -2.103439, 0.0, 0.0, 0.0),
    11: (1.832059, -0.3741947, 0.8028174, -1.466917, 1.323842, -0.4837835, 0.0, 0.0),
    12: (-1.046872, -0.2109846, 0.7776746, -1.679265, 1.26192, 0.0, 0.0, 0.0),
    13: (98.546743, 0.04634829, 0.2205788, -0.4205415, 0.3212317, -0.1034005, 0.0, 0.0),
    14: (-9.931645, 0.01187069, -0.06440328, 0.08357, -0.02907811, 0.003051794, 0.0, 0.0),
    15: (-49.997029, -0.2949338, 0.4122908, -0.5110362, 0.3681136, -0.1096749, 0.01052823, 0.0),
    16: (-6.899504, -0.2300065, -0.005936136, 0.05990223, -0.072797, 0.08372566, -0.04170945, 0.006282552),
    17: (-1.636345, -0.3409811, 0.1801833, -0.05984591, 0.005159937, 0.005985694, -0.002782619, 0.0003498085),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.0, 2.25, 1.5168),  # 1
    (15.0, 2.25, None),
    (12.185, 1.0, 1.7725),
    (2.896, 1.92, None),
    (-97.558, 1.0, 1.5441),  # 5
    (1.877, 1.33, None),
    (4.258, 1.32, 1.82943),
    (-5.483, 0.62, None),
    (0.0, 0.05, None),
    (3.193, 0.79, 1.5441),  # 10
    (-1.54, 0.05, None),
    (-1.554, 0.4, 1.651),
    (10.213, 0.05, None),
    (2.983, 0.79, 1.5441),
    (-3.111, 0.05, None),  # 15
    (1.498, 0.41, 1.651),
    (1.151, 0.62, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.35, None),  # 19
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
