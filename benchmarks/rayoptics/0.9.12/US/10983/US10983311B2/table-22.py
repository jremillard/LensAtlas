"""Miniature camera lens, 7 elements, 4.05 mm, f/1.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.1918, -0.0136, 0.008538, -0.09369, 0.2114, -0.28597, 0.24015, -0.11925, 0.031959, -0.00359),
    3: (0.704, 0.066587, -0.29792, 0.25697, 0.17631, -0.58682, 0.62363, -0.35864, 0.10993, -0.01426),
    4: (0.553, 0.09571, -0.24982, 0.062442, 0.75291, -1.6839, 1.9527, -1.3438, 0.51489, -0.08485),
    5: (76.8244, -0.01031, -0.05781, 0.15217, -0.2756, 0.48308, -0.67709, 0.61504, -0.30655, 0.061757),
    6: (-5.2826, -0.07034, -0.0103, 0.22411, -0.56517, 1.1562, -1.683, 1.516, -0.74665, 0.15141),
    7: (-0.5641, -0.07164, 0.060535, -0.01658, 0.027107, 0.095331, -0.36363, 0.48384, -0.28753, 0.064288),
    8: (71.3649, -0.04728, 0.091173, -0.50835, 1.499, -3.0179, 4.0067, -3.3148, 1.54, -0.3014),
    9: (99.0, -0.16426, 0.24366, -0.55556, 1.0972, -2.0169, 2.5325, -1.8561, 0.71596, -0.11198),
    10: (-74.8292, -0.2629, 0.43228, -1.2691, 3.305, -5.9696, 6.6268, -4.2949, 1.4943, -0.21671),
    11: (62.0926, -0.20168, 0.23394, -0.51814, 1.0396, -1.4172, 1.1876, -0.58418, 0.15486, -0.01707),
    12: (99.0, -0.05267, -0.03817, 0.002775, 0.062461, -0.07734, 0.035064, -0.00402, -0.00112, 0.000234),
    13: (-5.8396, -0.0374, -0.0617, 0.089179, -0.06977, 0.041503, -0.01591, 0.003516, -0.00041, 1.89e-05),
    14: (-1.3384, -0.15403, 0.047711, 0.005464, -0.00127, -0.00177, 0.000792, -0.00014, 1.26e-05, -4.5e-07),
    15: (-9.3344, -0.15456, 0.12466, -0.0797, 0.036052, -0.01116, 0.00228, -0.00029, 2.14e-05, -6.8e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.3851, None),  # 1
    (1.9686, 0.4065, 1.55),
    (2.8993, 0.03, None),
    (2.5342, 0.6336, 1.55),
    (18.7752, 0.0037, None),  # 5
    (2.9108, 0.22, 1.67),
    (1.9067, 0.3216, None),
    (60.5955, 0.4444, 1.55),
    (-63.436, 0.1093, None),
    (13.8611, 0.3148, 1.67),  # 10
    (12.9734, 0.274, None),
    (-37.6923, 0.6582, 1.55),
    (-1.3312, 0.291, None),
    (-3.5793, 0.3, 1.54),
    (1.4918, 0.2924, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.4794, None),  # 17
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
