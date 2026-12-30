"""Miniature camera lens, 5 elements, 3.73 mm, f/2.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-15.36387, -0.1431379, 2.181283, -3.134828, -11.83136, 66.55814, -140.4484, 178.7941, -274.0186, 304.1017, 686.8786, -2680.284, 3178.536, -1453.945, 131.6676),
    2: (-59.62706, -0.06676352, 0.2855559, -0.9316515, -4.025538, 26.31117, -42.79578, -17.39833, 81.88639, 54.17156, -189.5847, -33.97825, 214.7744, -27.83435, -66.26603),
    3: (-96.65231, 0.186611, -2.159879, 4.360765, 4.75455, -25.60067, 13.44066, 41.98485, -5.716425, -102.653, -80.94709, 482.2607, -481.7941, 143.9982, 7.887787),
    4: (5.802951, 0.05089565, -0.5641846, 1.01958, 2.208244, -6.318067, 4.520063, 2.994437, -2.962509, -7.539691, 6.986635, 15.22812, -20.23425, -0.610861, 5.135883),
    5: (-101.0, -0.06015433, 0.2023028, 1.025777, -22.31635, 113.8186, -280.8933, 270.1973, 365.7568, -1436.068, 1755.206, -800.0804, -216.7209, 340.5287, -90.49537),
    6: (-3.121441, 0.01605217, -0.3773076, -0.1605296, 0.8545475, -1.77172, 7.585217, -16.09861, 2.600485, 35.81661, -43.04036, 3.912932, 16.42474, -3.756232, -1.999222),
    7: (-100.5514, -0.1633596, 0.2859654, -2.401622, 2.809302, 6.791903, -23.44662, 22.33047, -11.40851, 21.29923, -24.86716, -4.873629, 20.55179, -7.657335, -0.1544427),
    8: (-12.17915, -0.4706311, 0.2574317, -0.5322338, 0.7023893, -1.648062, 2.850588, -2.364646, 1.020612, -0.6390493, 0.7446534, -0.4810698, 0.1575336, -0.03337434, 0.005040902),
    9: (-35.4165, 0.01181103, -1.265861, -0.4566393, 3.701953, -2.713858, 0.2294602, -0.1714414, 0.581688, -0.2255137, 0.04903667, -0.1278817, 0.1049249, -0.03267115, 0.003630711),
    10: (-4.35057, 0.07911942, -1.48758, 1.32322, 1.552784, -2.942521, 1.380548, -0.01262518, -0.04775333, -0.06061421, 0.001666021, 0.01385286, 0.002314263, -0.003542479, 0.0006272792),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2043, 0.4383, 1.533914),  # 1
    (-362.1279, 0.1, None),
    (-2.4172, 0.3499, 1.633506),
    (-61.6446, 0.1217, None),
    (2.758, 0.3998, 1.533914),  # 5
    (6.8268, 0.6794, None),
    (5.2657, 0.4999, 1.533914),
    (0.9379, 0.0999, None),
    (1.2241, 0.3998, 1.533914),
    (1.9452, 0.4, None),  # 10
    (0.0, 0.1, 1.51633),
    (0.0, 0.28455, None),  # 12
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
