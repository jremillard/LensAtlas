"""Miniature camera lens, 6 elements, 5.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (0.0074, -0.0060552, 0.073113, -0.4168, 1.5157, -3.7001, 6.2722, -7.5379, 6.4852, -3.9914, 1.7352, -0.51765, 0.1002, -0.011251, 0.00055107),
    2: (3.7742, -0.032801, -0.11725, 1.1008, -5.6829, 19.338, -45.355, 75.321, -89.877, 77.298, -47.474, 20.3, -5.7387, 0.96368, -0.072757),
    3: (0.0, -0.053518, 0.16497, -1.2913, 7.5916, -28.683, 73.579, -132.59, 170.74, -157.84, 103.89, -47.501, 14.336, -2.5673, 0.20661),
    4: (3.2789, -0.0177, 0.068857, -0.31582, 1.6636, -6.1489, 16.898, -35.678, 57.682, -69.847, 61.467, -37.811, 15.325, -3.6645, 0.39096),
    5: (0.0, -0.075976, 0.40155, -3.188, 16.295, -56.875, 139.54, -245.73, 313.8, -290.59, 192.88, -89.267, 27.298, -4.9456, 0.40089),
    6: (0.0, -0.10063, 0.26276, -1.2114, 4.1858, -10.664, 19.929, -27.445, 27.827, -20.611, 10.963, -4.0577, 0.98761, -0.14142, 0.0089811),
    7: (11.4219, -0.17966, 0.35563, -1.3686, 4.4457, -10.4, 17.45, -21.264, 18.959, -12.357, 5.821, -1.9292, 0.42653, -0.056448, 0.0033798),
    8: (-6.7398, -0.17681, 0.17532, -0.34583, 0.66154, -0.93214, 0.9453, -0.69437, 0.37075, -0.14333, 0.039594, -0.0076095, 0.00096617, -7.2874e-05, 2.4738e-06),
    9: (0.1846, -0.048915, -0.0095253, 0.0077279, 0.00041132, 0.00079664, -0.0032248, 0.0029372, -0.0016206, 0.00061537, -0.00016035, 2.7816e-05, -3.0548e-06, 1.9187e-07, -5.2502e-09),
    10: (0.0799, -0.0050207, -0.037031, 0.08394, -0.10443, 0.084724, -0.045244, 0.016277, -0.0040354, 0.00069727, -8.3631e-05, 6.8013e-06, -3.5572e-07, 1.0705e-08, -1.3916e-10),
    11: (2.1093, -0.16418, 0.044596, 0.0076309, -0.010091, 0.0041078, -0.0010465, 0.00018688, -2.419e-05, 2.2842e-06, -1.558e-07, 7.4735e-09, -2.391e-10, 4.5795e-12, -3.9718e-14),
    12: (-1.0178, -0.17178, 0.089921, -0.041148, 0.015024, -0.0041405, 0.00084309, -0.00012635, 1.3924e-05, -1.1226e-06, 6.5309e-08, -2.665e-09, 7.2306e-11, -1.1706e-12, 8.5539e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.0613, 0.8663, 1.54),  # 1
    (7.411, 0.092, None),
    (16.427, 0.2975, 1.67),
    (6.648, 0.4091, None),
    (30.0852, 0.4402, 1.54),  # 5
    (-54.4097, 0.2857, None),
    (-9.591, 0.4847, 1.62),
    (11.3701, 0.2967, None),
    (5.6611, 0.7053, 1.54),
    (-3.6036, 0.5195, None),  # 10
    (12.1994, 0.9207, 1.54),
    (1.8047, 0.4112, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.6865, None),  # 14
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
