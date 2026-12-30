"""Miniature camera lens, 7 elements, 8.9 mm, f/1.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.43  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-4.7669, 0.020053, -0.0024745, 0.00033756, 0.00016491, -0.00014277, 5.2908e-05, -1.1113e-05, 1.272e-06, -6.2952e-08),
    2: (16.9523, -0.0015625, 0.00089377, -0.00114, 0.00094728, -0.00050017, 0.00016361, -3.2204e-05, 3.4885e-06, -1.6104e-07),
    3: (57.7746, -4.9092e-05, 0.0012732, -0.00038304, 0.00027355, -0.00016038, 6.6193e-05, -1.6098e-05, 2.0933e-06, -1.1234e-07),
    4: (4.8453, 0.0010919, 0.0018973, -0.00054566, 0.0002603, 3.8661e-05, -9.1217e-05, 4.4996e-05, -9.8007e-06, 8.3863e-07),
    5: (52.8435, -0.0067182, 0.0003057, -0.00027803, -1.3557e-06, 9.9188e-05, -7.0109e-05, 2.2647e-05, -3.5112e-06, 1.8961e-07),
    6: (98.9463, -0.0071787, 0.0014876, -0.0016881, 0.001241, -0.00065984, 0.0002324, -5.3934e-05, 7.4589e-06, -4.8556e-07),
    7: (-49.5, -0.019667, 0.002377, -0.0031376, 0.0025338, -0.0015075, 0.00059719, -0.00014925, 2.1078e-05, -1.2745e-06),
    8: (74.8589, -0.019543, 0.0046327, -0.0043288, 0.0027936, -0.0012443, 0.00036584, -6.7167e-05, 6.9784e-06, -3.0937e-07),
    9: (33.5964, -0.015943, 0.0043402, -0.0010753, 0.00011081, 8.7145e-06, -4.5804e-06, 6.3284e-07, -3.912e-08, 9.0141e-10),
    10: (-96.601, -0.018587, 0.0044498, -0.00078826, 8.3383e-05, -3.7865e-06, -2.1983e-07, 4.1641e-08, -2.2095e-09, 4.0889e-11),
    11: (-3.9098, -0.0097947, 0.00036942, 8.6053e-05, -2.6269e-05, 3.1328e-06, -2.5312e-07, 1.4289e-08, -4.5993e-10, 6.0651e-12),
    12: (49.5, 0.001405, -0.0017124, 0.00036964, -4.2906e-05, 2.6797e-06, -8.7334e-08, 1.2868e-09, -4.601e-12, -7.5235e-15),
    13: (-4.7833, -0.020301, 0.0031485, -0.00023826, 1.1172e-05, -3.4316e-07, 6.9053e-09, -8.7262e-11, 6.2324e-13, -1.897e-15),
    14: (-95.6033, -0.011502, 0.0014227, -9.4639e-05, 3.171e-06, -2.4818e-08, -1.9478e-09, 7.2613e-11, -1.0264e-12, 5.3913e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.1168, 1.0942, 1.55),  # 1
    (13.2606, 0.2515, None),
    (19.2222, 0.4149, 1.67),
    (7.2668, 0.3967, None),
    (14.7157, 0.4076, 1.55),  # 5
    (20.7206, 0.4385, None),
    (215.7908, 0.4464, 1.67),
    (33.319, 0.6934, None),
    (19.7999, 0.7693, 1.65),
    (12.9079, 0.707, None),  # 10
    (4.979, 0.9745, 1.55),
    (230.0, 1.7593, None),
    (-4.3543, 0.6444, 1.54),
    (11.4616, 0.4987, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.2864, None),  # 16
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
