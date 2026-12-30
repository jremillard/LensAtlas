"""Miniature camera lens, 7 elements, 6.24 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.0069, -0.0013931, -0.0040012, 0.0080607, -0.010843, 0.0083695, -0.0038175, 0.00095083, -0.0001079, 1.8005e-06),
    3: (-99.0, -0.056757, 0.11196, -0.12351, 0.095205, -0.05366, 0.021943, -0.0060954, 0.001002, -7.1774e-05),
    4: (38.0697, -0.058756, 0.083388, -0.070562, 0.033218, -0.001817, -0.0063644, 0.0035949, -0.00095349, 0.00011176),
    5: (0.6127, -0.17431, 0.31714, -0.7112, 0.91013, -0.62576, 0.22572, -0.036348, 0.0016351, -0.00025632),
    6: (-0.0504, -0.22, 0.38931, -0.73917, 0.6859, -0.044629, -0.44716, 0.37652, -0.12831, 0.016262),
    7: (-1.4696, -0.046161, 0.15262, -0.19765, 0.24174, -0.23325, 0.30152, -0.36075, 0.2307, -0.056132),
    8: (-19.4528, -0.033167, 0.063319, 0.13027, -0.41948, 0.72581, -0.75445, 0.46151, -0.15218, 0.021617),
    9: (-6.816, -0.063922, 0.090441, 0.030226, -0.31853, 0.88907, -1.4013, 1.2972, -0.66039, 0.14422),
    10: (-99.0, -0.09035, -0.21443, 1.2242, -4.234, 8.9279, -11.807, 9.5257, -4.2949, 0.82825),
    11: (50.8231, -0.098869, -0.029194, 0.25138, -0.83147, 1.5257, -1.6951, 1.1293, -0.4171, 0.065886),
    12: (-44.4199, -0.18146, 0.16137, -0.41784, 0.61917, -0.63078, 0.43299, -0.18166, 0.041364, -0.0038971),
    13: (-85.9128, -0.086672, -0.078118, 0.12015, -0.14049, 0.10545, -0.042891, 0.0090468, -0.0008587, 1.985e-05),
    14: (2.5691, -0.36046, 0.50898, -0.52616, 0.40611, -0.21481, 0.07378, -0.015594, 0.001839, -9.2661e-05),
    15: (59.5273, -0.35221, 0.4111, -0.37582, 0.25457, -0.11917, 0.036643, -0.0070372, 0.00076464, -3.5805e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.9097, None),  # 1
    (1.8627, 1.2021, 1.55),
    (2110.5768, 0.03, None),
    (11.0372, 0.24, 1.67),
    (2.2277, 0.03, None),  # 5
    (1.9386, 0.2574, 1.65),
    (2.2533, 0.3961, None),
    (3.8543, 0.2476, 1.55),
    (3.1815, 0.5209, None),
    (-62.4099, 0.3551, 1.67),  # 10
    (-11.346, 0.6859, None),
    (3.9176, 0.24, 1.55),
    (3.382, 0.5096, None),
    (-4.443, 0.425, 1.54),
    (26.5099, 0.3921, None),  # 15
    (0.0, 0.11, 1.52),
    (0.0, 0.2982, None),  # 17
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
