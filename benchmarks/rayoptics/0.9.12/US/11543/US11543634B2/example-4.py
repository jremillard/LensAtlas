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
    1: (-0.0063, -0.0021045, -0.0037522, 0.007718, -0.012185, 0.01137, -0.0066223, 0.0023174, -0.00044937, 3.6629e-05),
    2: (-3.3435, -0.024088, 0.051814, -0.051819, 0.03202, -0.0093934, -0.0010972, 0.0017755, -0.00052062, 5.3244e-05),
    3: (-99.0, -0.048841, 0.075466, -0.073454, 0.036149, 0.008183, -0.021715, 0.012143, -0.0030699, 0.00030295),
    4: (0.0508, -0.1663, 0.15801, -0.25247, 0.29514, -0.1658, 0.0061045, 0.040784, -0.019011, 0.0027659),
    5: (0.0104, -0.16632, 0.11735, -0.18449, 0.18898, 0.067658, -0.3224, 0.28271, -0.10698, 0.015309),
    6: (-0.9016, -0.013701, 0.068219, -0.22744, 0.8294, -1.6578, 2.1607, -1.8066, 0.86334, -0.17568),
    7: (-4.0517, -0.039806, 0.086112, 0.1085, -0.42373, 0.84313, -0.9999, 0.68326, -0.24381, 0.035172),
    8: (-1.8689, -0.067773, 0.129, -0.11033, 0.20224, -0.34368, 0.40068, -0.29127, 0.10981, -0.012841),
    9: (-99.0, -0.11497, -0.17097, 1.0581, -3.8996, 8.7146, -12.175, 10.349, -4.9088, 0.99443),
    10: (44.7559, -0.10981, -0.0058515, 0.15051, -0.57087, 1.1299, -1.3335, 0.9366, -0.36399, 0.060581),
    11: (-54.3696, -0.14847, 0.065487, -0.2383, 0.39624, -0.42855, 0.29708, -0.12161, 0.026602, -0.0023949),
    12: (-72.2771, -0.099825, -0.058877, 0.062598, -0.04314, 0.010697, 0.0096518, -0.0073115, 0.0018011, -0.00015576),
    13: (2.1193, -0.32037, 0.40394, -0.40367, 0.31512, -0.16774, 0.057396, -0.012026, 0.001404, -7.0027e-05),
    14: (99.0, -0.31953, 0.34689, -0.31456, 0.21973, -0.10642, 0.033614, -0.0065893, 0.00072746, -3.449e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8762, 1.2498, 1.55),  # 1
    (-11.4679, 0.03, None),
    (-142.4094, 0.24, 1.67),
    (2.6357, 0.056, None),
    (2.1265, 0.2632, 1.65),  # 5
    (2.69, 0.3942, None),
    (14.4242, 0.24, 1.55),
    (4.325, 0.4338, None),
    (336.8275, 0.3599, 1.67),
    (-12.0188, 0.6898, None),  # 10
    (3.8502, 0.24, 1.55),
    (3.3975, 0.5364, None),
    (-4.0937, 0.4168, 1.54),
    (-17690.6535, 0.392, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.298, None),  # 16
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
