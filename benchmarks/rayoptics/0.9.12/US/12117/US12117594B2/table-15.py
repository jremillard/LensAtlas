"""Miniature camera lens, 7 elements, 6.34 mm, f/1.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.81, 0.0141, -0.00709, 0.0123, -0.0117, 0.0068, -0.00241, 0.000504, -5.58e-05, 2.4e-06),
    2: (-54.3, -0.0445, 0.049, -0.0209, -0.00584, 0.0129, -0.00748, 0.00224, -0.000347, 2.19e-05),
    3: (-23.3, -0.0442, 0.0367, -0.0144, -0.00485, 0.00925, -0.00511, 0.00147, -0.000222, 1.36e-05),
    4: (-8.7, -0.00714, -0.0185, 0.0465, -0.0614, 0.0494, -0.0251, 0.00788, -0.00141, 0.000109),
    5: (18.0, -0.00463, -0.0226, 0.0418, -0.0598, 0.0526, -0.0293, 0.01, -0.00191, 0.000156),
    6: (98.0, -0.0208, 0.00683, -0.00923, 0.00278, 0.00139, -0.00176, 0.000775, -0.000165, 1.4e-05),
    7: (55.8, -0.0651, 0.0505, -0.0604, 0.0526, -0.0312, 0.0123, -0.00304, 0.000417, -2.41e-05),
    8: (32.4, -0.0606, 0.0406, -0.0322, 0.0184, -0.007, 0.00177, -0.000289, 2.73e-05, -1.12e-06),
    9: (-3.58, -0.0227, 0.0228, -0.0148, 0.00594, -0.00163, 0.000309, -3.85e-05, 2.81e-06, -9.09e-08),
    10: (-0.718, 0.00149, -0.000674, -0.000493, 8.54e-05, 4.35e-05, -2.19e-05, 4.61e-06, -4.63e-07, 1.77e-08),
    11: (-15.0, 0.0361, -0.0186, 0.00489, -0.0011, 0.000183, -2.01e-05, 1.37e-06, -5.26e-08, 8.61e-10),
    12: (8.06, 0.034, -0.0126, 0.00181, -0.000132, 1.6e-06, 7.45e-07, -8.54e-08, 4.27e-09, -8.35e-11),
    13: (-33.3, -0.0518, 0.00812, -0.00116, 0.000265, -4.35e-05, 4.06e-06, -2.15e-07, 6.06e-09, -7.16e-11),
    14: (-4.48, -0.0363, 0.00846, -0.00164, 0.000227, -2.04e-05, 1.16e-06, -4.05e-08, 7.94e-10, -6.7e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.2929, 0.8569, 1.55),  # 1
    (6.6057, 0.05, None),
    (4.2668, 0.3377, 1.67),
    (4.1343, 0.4733, None),
    (16.7587, 0.7084, 1.54),  # 5
    (-28.8879, 0.3616, None),
    (-15.2933, 0.5079, 1.67),
    (23.2574, 0.5876, None),
    (29.6725, 1.0, 1.55),
    (-4.8713, 0.1, None),  # 10
    (6.4201, 0.8224, 1.54),
    (11.8107, 0.9167, None),
    (5.0578, 0.6, 1.54),
    (1.8204, 0.5312, None),
    (0.0, 0.21, 1.517),  # 15
    (0.0, 0.5364, None),  # 16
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
