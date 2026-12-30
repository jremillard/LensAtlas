"""Miniature camera lens, 6 elements, 4.434 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.27423, 0.004294, 0.0066904, -0.030512, -0.00021677, 0.006924, 0.018958, -0.025598),
    2: (132.46, -0.11657, 0.12021, -0.045125, -0.052342, 0.0084167, 0.018521, -0.010367),
    3: (54.124, -0.139, 0.1952, -0.065034, -0.038705, -0.001238, 0.015688, 6.9566e-05),
    4: (4.8512, -0.057375, 0.10002, -0.030689, 0.0060254, -0.027741, 0.052435, -0.026946),
    5: (0.0, -0.10755, -0.019056, -0.009653, -0.0216, 0.050122, 0.0050871, -0.0068572),
    6: (-5.2949, -0.086978, -0.033074, 0.010432, 0.018193, -0.011399, 0.0046331, 0.0018748),
    7: (-103.45, -0.10933, 0.076269, -0.012337, -0.001555, 0.0013785, -0.0014262, 0.00030767),
    8: (-192.29, -0.11158, 0.060509, -0.0022382, -0.0023317, -0.00031165, 0.00012937, 3.0003e-06),
    9: (-5.0164, -0.064599, 0.0045523, 0.00010292, -0.00096939, 0.00059272, -0.00018914, 2.2639e-05),
    10: (0.0, 0.023688, -0.02971, 0.0091054, -0.0015564, 0.00017183, -1.5412e-05, 7.4571e-07),
    11: (-1.8327, 0.020563, -0.01585, 0.0058112, -0.00099052, 8.9636e-05, -4.2268e-06, 8.3214e-08),
    12: (-4.9266, 0.0071025, -0.0080498, 0.0026522, -0.00051374, 5.2486e-05, -2.6785e-06, 5.8466e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.682, 0.57, 1.5439),  # 1
    (15.248, 0.061, None),
    (8.681, 0.319, 1.6448),
    (3.018, 0.43, None),
    (-23.983, 0.313, 1.741),  # 5
    (-6.62, 0.324, None),
    (-5.49, 0.453, 1.6355),
    (-15.674, 0.362, None),
    (2.835, 0.689, 1.5352),
    (-12.041, 0.624, None),  # 10
    (-1.362, 0.264, 1.741),
    (-5.979, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.139, None),  # 14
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
