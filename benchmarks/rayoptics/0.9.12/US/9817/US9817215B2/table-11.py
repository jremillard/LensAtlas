"""Miniature camera lens, 6 elements, 2.07 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-572.0, 0.138, -0.084, 0.0385, -0.00954, -0.00191, 0.00107),
    2: (-375.0, 0.141, -0.131, 0.014, 0.108, -0.111, 0.0384),
    3: (1.88, -0.0373, -0.574, 1.15, -0.989, 0.688, 0.135),
    4: (7.5, -0.292, -0.602, 1.38, -2.4, -3.42, -0.851),
    6: (99.0, -0.116, 0.236, -3.04, 10.5, -0.114, 2.08e-08),
    7: (2.39, -0.0424, -0.728, 0.0792, 2.28, -1.7, 1.74),
    8: (7.21, 0.0234, -0.952, 1.43, 2.14, -0.212, 0.426),
    9: (88.9, 0.0, -0.412, 0.697, -0.681, 0.765, -0.137),
    10: (12.9, -0.00457, 0.0106, -0.164, 0.105, -0.0275, -0.106),
    11: (-0.81, 0.429, -0.498, 0.429, -0.0569, -0.0997, 0.059),
    12: (-19000.0, -0.162, 0.0612, -0.00388, 0.000327, -0.000214, -1.71e-05),
    13: (-5.58, -0.128, 0.0714, -0.0306, 0.00699, -0.000791, 3.71e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-20.158, 0.383, 1.545),  # 1
    (-6.309, 0.17, None),
    (1.715, 0.304, 1.651),
    (1.61, 0.124, None),
    (0.0, -0.003, None),  # 5
    (5.984, 0.448, 1.545),
    (-1.752, 0.085, None),
    (-2.009, 0.2, 1.651),
    (-7.831, 0.229, None),
    (-3.981, 0.62, 1.545),  # 10
    (-0.675, 0.223, None),
    (7.283, 0.453, 1.535),
    (0.745, 0.319, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.386, None),  # 15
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
