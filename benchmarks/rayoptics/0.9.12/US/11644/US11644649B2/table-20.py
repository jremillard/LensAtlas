"""Miniature camera lens, 6 elements, 5.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.2278, 0.0018909, -0.028282, 0.10476, -0.18483, 0.17713, -0.089531, 0.018692),
    2: (48.7879, -0.098082, 0.51415, -1.3984, 2.0917, -1.7638, 0.78582, -0.14238),
    3: (5.1133, -0.12271, 0.5693, -1.7477, 3.0032, -2.816, 1.3714, -0.27322),
    4: (7.1211, -0.029081, 0.17538, -0.72322, 1.9002, -2.3812, 1.5699, -0.4513),
    6: (93.6492, -0.042861, 0.10303, -0.43286, 1.8696, -3.2574, 2.7821, -0.944),
    7: (-93.6044, -0.054175, -0.044204, 0.12262, 0.32198, -0.9244, 0.9364, -0.27434),
    8: (7.2265, -0.07124, -0.026216, 0.11023, -0.11853, 0.050719, 0.056533, -0.040307),
    9: (-5.6887, -0.0176, 0.012424, -0.031222, 0.057433, -0.040277, 0.0060797, 0.0019906),
    10: (3.4459, 0.034609, -0.18041, 0.14023, -0.053495, -0.038988, 0.055693, -0.022848),
    11: (-26.4291, 0.058053, -0.16735, 0.16432, -0.10233, 0.043565, -0.010226, 0.00089608),
    12: (-0.4123, 0.027352, -0.052625, 0.050675, -0.032122, 0.012698, -0.0025636, 0.00020125),
    13: (0.4129, -0.044138, -0.029895, 0.031213, -0.017025, 0.0054062, -0.00095459, 7.1443e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8565, 0.642, 1.55),  # 1
    (12.0101, 0.03, None),
    (5.4691, 0.21, 1.67),
    (5.3853, 0.2014, None),
    (0.0, 0.0603, None),  # 5
    (9.5997, 0.2684, 1.55),
    (6.1044, 0.3018, None),
    (-6.0606, 0.7058, 1.65),
    (-4.9382, 0.9357, None),
    (-2.4021, 0.21, 1.55),  # 10
    (-6.9951, 0.9098, None),
    (-2.2283, 0.4831, 1.55),
    (-6.7231, 0.1757, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.1759, None),  # 15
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
