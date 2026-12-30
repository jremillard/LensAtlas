"""Miniature camera lens, 6 elements, 3.56 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.001873, 0.044254, -0.13456, 0.38559, -0.65329, 0.64785, -0.26891, 0.0, 0.0),
    2: (0.0, -0.15523, 0.63307, -2.2047, 8.6274, -25.692, 46.242, -43.912, 16.616, 0.0),
    3: (0.0, -0.15547, 0.71096, -1.2316, 0.90981, 0.91265, -3.0463, 3.985, -2.6682, 0.0),
    4: (0.0, -0.01946, 0.57422, -1.9281, 7.0202, -19.711, 36.729, -37.226, 16.226, 0.0),
    5: (0.0, -0.21955, 0.43634, -3.4249, 17.695, -59.219, 116.77, -118.64, 40.068, 12.988),
    6: (0.0, -0.23572, 0.27717, -1.0393, 3.0164, -5.6586, 6.7556, -3.7314, 0.5431, 0.0),
    7: (5.0, -0.18044, -0.12033, 1.1802, -3.8118, 8.0765, -9.8408, 6.6426, -2.3186, 0.32582),
    8: (-89.8305, -0.1732, -0.05309, 0.56184, -1.415, 2.3968, -2.355, 1.2822, -0.36141, 0.041179),
    9: (-81.8297, 0.01744, -0.10564, -0.20867, 0.5403, -0.66241, 0.4663, -0.18855, 0.041777, -0.00402),
    10: (4.0686, 0.14545, -0.16335, -0.14235, 0.41133, -0.43766, 0.26106, -0.08846, 0.015817, -0.00116),
    11: (-1.2068, 0.082897, -0.19125, 0.15809, -0.06686, 0.017382, -0.00295, 0.000324, -2.1e-05, 6.13e-07),
    12: (-76.0374, -0.03109, -0.02182, 0.012666, -0.00132, -0.0007, 0.000229, -2.5e-05, 9.82e-07, 1.01e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2303, 0.5345, 1.55),  # 1
    (5.1564, 0.0396, None),
    (6.4276, 0.21, 1.68),
    (2.4423, 0.1802, None),
    (16.0176, 0.2385, 1.65),  # 5
    (22.0557, 0.1575, None),
    (-28.3158, 0.3133, 1.55),
    (-5.8096, 0.5379, None),
    (11.5543, 0.3299, 1.62),
    (-5.2668, 0.6203, None),  # 10
    (-1.6814, 0.2983, 1.54),
    (5.1471, 0.13, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.29, None),  # 14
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
