"""Miniature camera lens, 7 elements, 1.74 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.089  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-0.3222, 0.019159, -0.003994, 0.00065963, -7.478e-05, 5.8485e-06, -2.5275e-07, 2.5337e-09, 1.454e-10, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.0053, -0.00098172, 0.076128, -0.12976, -0.010197, 0.52775, -1.1836, 1.4624, -1.1863, 0.66633, -0.26229, 0.071247, -0.012735, 0.0013469, -6.3745e-05),
    3: (1.9762, 0.054062, 0.012278, 0.007889, -0.016871, 0.015671, -0.0080534, 0.0014386, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (9.2529, 0.14256, -0.0063422, 0.1378, -0.34956, 0.59038, -0.55586, 0.20525, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-13.9461, -0.0098398, -0.015157, -0.47165, 1.02, -1.4821, 1.2578, -0.42578, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (60.699, -0.008769, -0.20374, 0.35568, -1.1594, 2.2168, -1.9918, 0.73407, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (1.0255, 0.057668, -0.037137, 0.038158, -0.69332, 2.5028, -3.9297, 2.2059, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-17.4532, -0.48742, 1.1463, -2.5795, 4.2659, -4.8638, 3.1965, -0.92585, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-43.9776, -0.051702, -0.47359, 1.4641, -2.8176, 3.0912, -1.872, 0.44192, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-9.0821, -0.099111, 0.05413, -0.025716, 0.0027219, -0.0029341, 0.0041003, -0.0011098, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-1.8276, 0.036274, 0.053007, -0.29258, 0.62442, -0.79666, 0.66154, -0.36748, 0.13606, -0.032319, 0.0044608, -0.00027212, 0.0, 0.0, 0.0),
    12: (-4.2692, -0.1023, 0.071642, 0.035844, -0.16477, 0.23624, -0.19544, 0.10112, -0.033091, 0.0066507, -0.00074926, 3.624e-05, 0.0, 0.0, 0.0),
    13: (-0.2391, -0.13457, 0.035043, -0.0099054, 0.0053721, -0.002766, 0.00094159, -0.00020707, 2.9378e-05, -2.6032e-06, 1.3117e-07, -2.8719e-09, 0.0, 0.0, 0.0),
    14: (-5.463, -0.04174, 0.0092841, -0.0022759, 0.0010807, -0.00048191, 0.00013507, -2.3713e-05, 2.6383e-06, -1.8131e-07, 7.036e-09, -1.1813e-10, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (72.2426, 0.644, 1.54),  # 1
    (1.8107, 0.794, None),
    (3.1322, 0.6383, 1.67),
    (3.8422, 0.4213, None),
    (5.3868, 0.3156, 1.54),  # 5
    (51.7679, 0.171, None),
    (4.2038, 0.8479, 1.54),
    (-1.444, 0.0476, None),
    (6.4996, 0.2612, 1.67),
    (2.4593, 0.7035, None),  # 10
    (-3.9806, 0.7439, 1.54),
    (-0.8569, 0.038, None),
    (2.7194, 0.5184, 1.64),
    (0.8257, 0.666, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.093, None),  # 16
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
