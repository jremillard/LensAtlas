"""Miniature camera lens, 7 elements, 6.65 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.1919, -0.00203, 0.004512, -0.00941, 0.011638, -0.00927, 0.004683, -0.00146, 0.000257, -2e-05),
    3: (3.3617, -0.01681, 0.035239, -0.04998, 0.043145, -0.02319, 0.006987, -0.00077, -0.0001, 2.3e-05),
    4: (3.4705, -0.03238, 0.039293, -0.05775, 0.056097, -0.03643, 0.01544, -0.00397, 0.000552, -3.2e-05),
    5: (-0.0849, -0.01222, 0.023641, -0.04316, 0.058018, -0.05039, 0.027831, -0.00923, 0.001646, -0.00012),
    6: (-0.0813, 0.007957, 0.001087, 0.01923, -0.0479, 0.062967, -0.04828, 0.021893, -0.00543, 0.000567),
    7: (33.9147, -0.00071, 0.008201, -0.01496, 0.018937, -0.01117, 0.000475, 0.003304, -0.00171, 0.000283),
    8: (-57.2562, -0.02963, 0.03073, -0.09536, 0.16783, -0.19224, 0.13924, -0.06167, 0.015205, -0.0016),
    9: (98.8531, -0.03612, 0.035166, -0.06805, 0.082663, -0.06649, 0.034159, -0.01077, 0.001895, -0.00014),
    10: (6.7184, -0.05063, 0.018556, -0.01318, 0.009627, -0.00591, 0.002382, -0.00059, 8.25e-05, 4.8e-06),
    11: (-17.8545, -0.04384, 0.011733, -0.0032, 0.001023, -0.00034, 7.73e-05, -1e-05, 6.78e-07, -1.8e-08),
    12: (-19.4972, 0.000441, -0.00356, 0.000238, 4.91e-05, -9.5e-06, 7.73e-07, -3.6e-08, 9.59e-10, -1.1e-11),
    13: (-24.478, 0.014382, -0.00432, 0.000528, -2.4e-05, -1.7e-06, 3.11e-07, -2e-08, 6.19e-10, -8e-12),
    14: (-1.1011, -0.03395, 0.012173, -0.0019, 0.00018, -1.1e-05, 4.57e-07, -1.2e-08, 1.82e-10, -1.2e-12),
    15: (-21.2995, -0.02452, 0.005523, -0.00077, 6.58e-05, -3.7e-06, 1.32e-07, -2.8e-09, 2.98e-11, -9.6e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.7366, None),  # 1
    (2.3315, 0.8035, 1.55),
    (5.3455, 0.0326, None),
    (4.5155, 0.32, 1.67),
    (2.9583, 0.1454, None),  # 5
    (4.7085, 0.472, 1.55),
    (11.4816, 0.4654, None),
    (-36.5168, 0.425, 1.67),
    (-37.126, 0.481, None),
    (11.931, 0.5, 1.65),  # 10
    (8.5103, 0.6375, None),
    (7.0081, 0.8634, 1.55),
    (-7.4012, 0.6259, None),
    (-4.4281, 0.65, 1.54),
    (4.1393, 0.3211, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.5302, None),  # 17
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
