"""Miniature camera lens, 7 elements, 4.075 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.13904, 0.01007, 0.0077631, -0.0027381, 0.00045816, 0.0016054, 0.0007783, -0.00072742),
    2: (-100.0, -0.0029597, -0.002137, 0.0058426, 0.00072236, -0.0039305, -0.0013489, 0.0018208),
    3: (-24.324, -0.022789, -0.00092919, 0.0033265, -0.0044108, 0.0012212, 0.00041561, 0.00067692),
    4: (-3.9606, -0.0051295, -0.0063569, 0.0043048, -0.0010943, -0.0025978, -0.0024541, 0.0052985),
    5: (16.348, -0.0038053, -0.044444, -0.024665, 0.0013272, 0.0054971, -0.0035351, 0.0039368),
    6: (26.592, -0.0088541, -0.035712, -0.005507, 0.0054781, 0.0045956, 0.0013659, -0.0019112),
    7: (3.9591, -0.06449, 0.010752, 0.0037018, -9.0235e-05, -0.00011447, 8.2499e-05, 8.9247e-06),
    8: (99.898, -0.062655, 0.0027584, 0.00027359, -0.00083184, -0.00019231, 0.00016579, 0.00013047),
    9: (-99.668, -0.033211, 0.0021703, 0.0014917, -0.0013377, -0.00015493, 3.7382e-05, 1.5896e-05),
    10: (-3.311, -0.052136, 0.018857, 4.7265e-05, -0.00014295, -4.6821e-05, 1.3699e-07, -4.1665e-06),
    11: (2.9052, -0.012946, -0.00013576, 6.323e-05, 6.7698e-06, 3.0368e-06, 9.0518e-07, 6.0175e-08),
    12: (-30.66, -0.011448, 0.00023213, 3.7496e-05, 1.7436e-06, -1.154e-06, -7.4493e-08, 6.9796e-08),
    13: (-0.19579, 0.002506, 0.0026783, 3.5203e-05, -1.3814e-05, -7.0859e-07, 1.8773e-08, 9.6939e-09),
    14: (-14.731, -0.023404, 0.0035732, -0.00048208, 1.9449e-05, 9.6282e-07, 1.1731e-08, -5.0715e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.026, 0.584, 1.5441),  # 1
    (7.544, 0.034, None),
    (4.567, 0.351, 1.651),
    (3.212, 0.575, None),
    (-4.94, 0.209, 1.6422),  # 5
    (-8.656, 0.033, None),
    (7.933, 0.438, 1.7492),
    (60.437, 0.519, None),
    (-27.084, 0.666, 1.5352),
    (-1.332, 0.043, None),  # 10
    (-5.278, 0.465, 1.5855),
    (-11.526, 0.378, None),
    (-2.919, 0.3, 1.5352),
    (2.45, 0.5, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.191, None),  # 16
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
