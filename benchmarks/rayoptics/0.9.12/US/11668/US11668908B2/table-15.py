"""Miniature camera lens, 6 elements, 5.39 mm, f/1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.4966, 0.036633, 0.001204, -0.00647, 0.0123, -0.01303, 0.008768, -0.0037, 0.0009, -9.9e-05),
    2: (2.4844, -0.02098, 0.015635, -0.00086, -0.01791, 0.030732, -0.02789, 0.014578, -0.00411, 0.000479),
    3: (-5.0173, -0.03154, 0.030769, -0.00549, -0.01795, 0.035867, -0.0355, 0.020531, -0.00644, 0.000846),
    4: (-7.3099, -0.00264, 0.022353, 0.004963, -0.05162, 0.12952, -0.17817, 0.14443, -0.06382, 0.012042),
    5: (14.3793, -0.0484, -0.03295, 0.1364, -0.41889, 0.76698, -0.8718, 0.60037, -0.22945, 0.037545),
    6: (22.2224, -0.09419, 0.030979, -0.02302, 0.021199, -0.02195, 0.008256, 0.002241, -0.00222, 0.000422),
    7: (50.0, -0.12802, 0.051495, -0.02544, 0.046269, -0.06577, 0.044992, -0.01679, 0.003656, -0.00039),
    8: (49.999, -0.09442, 0.026362, -0.00132, 0.006434, -0.0132, 0.009131, -0.00326, 0.000641, -5.5e-05),
    9: (-36.6538, -0.02063, -0.02299, 0.016498, -0.01155, 0.007069, -0.00291, 0.000705, -8.9e-05, 4.51e-06),
    10: (-4.8641, 0.004225, -0.01829, 0.006455, -0.00169, 0.000678, -0.0002, 3e-05, -2.2e-06, 6.4e-08),
    11: (0.3401, -0.06455, 0.013646, 0.001183, -0.00081, 0.000138, -1.2e-05, 6.51e-07, -1.8e-08, 2.2e-10),
    12: (-12.0127, -0.03841, 0.008959, -0.00137, 0.000146, -1.3e-05, 9.41e-07, -5.5e-08, 2.07e-09, -3.5e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0571, 0.8325, 1.55),  # 1
    (11.9867, 0.1206, None),
    (11.037, 0.385, 1.68),
    (4.3203, 0.4518, None),
    (-24.8937, 0.4197, 1.55),  # 5
    (-35.9624, 0.1427, None),
    (-327.688, 0.3639, 1.67),
    (312.7036, 0.5622, None),
    (16.0431, 0.6201, 1.55),
    (-3.8656, 1.0468, None),  # 10
    (-5.2505, 0.5005, 1.54),
    (3.2021, 0.4784, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.1459, None),  # 14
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
