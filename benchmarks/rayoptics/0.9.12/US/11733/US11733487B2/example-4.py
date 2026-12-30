"""Miniature camera lens, 6 elements, 5.49 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.2742, -0.0022465, -0.0068188, 0.017802, -0.028428, 0.026134, -0.01362, 0.003459, -0.00017538, -6.2079e-05),
    3: (-23.4811, -0.012328, 0.025259, -0.06167, 0.12501, -0.15951, 0.1242, -0.057847, 0.014748, -0.0015741),
    4: (0.0, -0.010827, 0.056093, -0.086083, 0.13885, -0.17329, 0.14024, -0.068453, 0.018276, -0.0020236),
    5: (6.0652, -0.0035806, 0.063088, -0.048464, -0.049304, 0.25552, -0.40793, 0.33653, -0.14317, 0.025012),
    6: (-16.4839, -0.11019, 0.14102, -0.47009, 1.073, -1.6386, 1.578, -0.92167, 0.29621, -0.039763),
    7: (-16.1639, -0.10072, 0.051088, -0.027389, -0.083956, 0.2028, -0.22498, 0.13929, -0.046045, 0.0064299),
    8: (-19.1005, -0.085646, 0.031332, -0.029447, 0.054326, -0.065638, 0.043531, -0.015513, 0.0027597, -0.00018848),
    9: (89.1961, -0.075128, 0.013041, -0.00038622, 0.0084805, -0.013327, 0.0091685, -0.0032064, 0.00055486, -3.7773e-05),
    10: (99.0, -0.0088203, -0.030361, 0.023024, -0.011125, 0.0037614, -0.00094847, 0.00016441, -1.5929e-05, 6.1552e-07),
    11: (-21.0141, -0.074885, 0.047221, -0.031843, 0.01917, -0.0076731, 0.0018835, -0.00027336, 2.1536e-05, -7.09e-07),
    12: (-21.3786, -0.23502, 0.12169, -0.037068, 0.0074515, -0.0009987, 8.8008e-05, -4.8931e-06, 1.5566e-07, -2.1611e-09),
    13: (-8.945, -0.091731, 0.039062, -0.01068, 0.0019422, -0.00024096, 2.0037e-05, -1.0665e-06, 3.2964e-08, -4.5146e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7188, None),  # 1
    (1.9268, 0.9098, 1.55),
    (9.1047, 0.1679, None),
    (-12.0642, 0.3206, 1.67),
    (13.5206, 0.372, None),  # 5
    (6.489, 0.2624, 1.62),
    (6.4398, 0.3111, None),
    (16.5266, 0.32, 1.67),
    (22.8715, 0.5736, None),
    (-150.0, 0.527, 1.55),  # 10
    (-3.219, 0.6785, None),
    (12.9962, 0.5, 1.54),
    (1.6837, 0.714, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2332, None),  # 15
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
