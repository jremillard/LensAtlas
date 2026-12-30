"""Miniature camera lens, 5 elements, 3.607 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22, A24, A26, A28, A30
    1: (-0.43782, -0.019657, -2.3463, 94.107, -1762.1, 19934.0, -149640.0, 780290.0, -2891200.0, 7668600.0, -14462000.0, 18933000.0, -16357000.0, 8384500.0, -1931100.0),
    2: (99.0, -0.23076, -2.5501, 62.305, -813.17, 7230.4, -46230.0, 216970.0, -751760.0, 1913600.0, -3523500.0, 4554200.0, -3910600.0, 1999800.0, -460240.0),
    3: (-99.0, -0.17874, 0.57308, -24.623, 588.23, -7317.1, 56487.0, -292260.0, 1051500.0, -2669600.0, 4771900.0, -5880700.0, 4758800.0, -2276800.0, 488220.0),
    4: (9.1955, -0.11543, 3.8999, -61.802, 631.62, -4384.4, 21488.0, -76110.0, 197010.0, -372830.0, 509900.0, -490450.0, 314500.0, -120610.0, 20908.0),
    9: (99.0, 0.030322, -0.30846, 2.1044, -13.28, 56.951, -158.1, 290.94, -362.49, 306.39, -171.45, 59.173, -10.263, 0.11137, 0.16443),
    10: (-96.433, 0.19732, 0.67725, -7.1254, 24.931, -53.766, 82.624, -96.281, 86.879, -60.273, 31.312, -11.681, 2.9332, -0.44173, 0.030034),
    11: (60.358, 0.29341, 0.48772, -4.2429, 11.617, -20.113, 24.853, -22.71, 15.43, -7.7282, 2.7992, -0.70998, 0.11921, -0.011878, 0.00053091),
    12: (-8.0517, -0.31146, 1.8438, -4.5184, 6.5693, -6.4281, 4.4649, -2.2617, 0.8457, -0.23353, 0.047066, -0.0067326, 0.0006475, -3.7528e-05, 9.8987e-07),
    13: (-2.5763, -0.74702, 1.3979, -1.8939, 1.77, -1.1669, 0.54126, -0.17349, 0.036912, -0.0046384, 0.00017054, 4.5119e-05, -8.1709e-06, 5.7897e-07, -1.6007e-08),
    14: (-0.96132, -0.83995, 1.1334, -1.2618, 1.0308, -0.61158, 0.2652, -0.084911, 0.020198, -0.0035626, 0.00046, -4.227e-05, 2.6189e-06, -9.8122e-08, 1.6801e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7297, 0.8, 1.543),  # 1
    (-135.7814, 0.0238, None),
    (10.1288, 0.23, 1.657),
    (3.6614, 0.2275, None),
    (0.0, 0.1, 1.516),  # 5
    (0.0, 0.28, 1.548),
    (0.0, 0.02, 1.529),
    (0.0, 0.2, None),
    (57.7271, 0.3657, 1.534),
    (-9.2491, 0.14, None),  # 10
    (14.3492, 0.45, 1.647),
    (4.2353, 0.2578, None),
    (0.9869, 0.5201, 1.534),
    (0.81, 0.5288, None),
    (0.0, 0.21, None),  # 15
    (0.0, 0.1862, None),  # 16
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
