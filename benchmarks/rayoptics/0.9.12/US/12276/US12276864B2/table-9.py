"""Miniature camera lens, 6 elements, 7.5 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.723, 0.03371, -0.01144, 0.0352, -0.05787, 0.05995, -0.03889, 0.01533, -0.00336, 0.00031),
    2: (-8.3, -0.1055, 0.3401, -0.6002, 0.7392, -0.6347, 0.3623, -0.1297, 0.02628, -0.00229),
    3: (-14.48, -0.1386, 0.3603, -0.6023, 0.758, -0.6569, 0.3577, -0.1092, 0.01469, -0.0002),
    4: (4.686, -0.07124, 0.2262, -0.814, 2.359, -4.39, 5.286, -3.991, 1.721, -0.3233),
    5: (2.162, -0.08936, 0.2603, -0.9441, 2.823, -5.317, 6.365, -4.758, 2.037, -0.385),
    6: (-13.13, -0.07935, 0.2191, -0.705, 2.049, -3.751, 4.213, -2.831, 1.031, -0.1571),
    7: (-8.3, -0.2338, 0.02901, 0.4857, -1.58, 3.095, -3.756, 2.604, -0.9083, 0.1073),
    8: (-6.777, -0.145, 0.1251, 0.07948, -0.2733, 0.3996, -0.3248, 0.1121, 0.00107, -0.00627),
    9: (-11.92, -0.00025, -0.04543, 0.07914, -0.1202, 0.0938, -0.03156, 0.00284, 0.00032, 1e-05),
    10: (1.643, 0.05441, -0.389, 0.6283, -0.6779, 0.49, -0.2248, 0.06322, -0.01015, 0.00073),
    11: (-12.15, -0.04534, -0.3282, 0.3407, -0.149, 0.04965, -0.02072, 0.00695, -0.0012, 8e-05),
    12: (-11.38, -0.1179, 0.07702, -0.2315, 0.3475, -0.2613, 0.1123, -0.02835, 0.00393, -0.00023),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.872, 1.236, 1.54),  # 1
    (-15.759, 0.03, None),
    (12.359, 0.23, 1.66),
    (3.738, 0.247, None),
    (7.583, 0.232, 1.64),  # 5
    (4.296, 1.106, None),
    (13.527, 0.331, 1.54),
    (2.653, 1.074, None),
    (-4.5, 0.566, 1.64),
    (-5.014, 0.03, None),  # 10
    (800.0, 0.44, 1.54),
    (-353.446, 0.418, None),
    (0.0, 0.11, None),
    (0.0, 0.35, None),  # 14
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
