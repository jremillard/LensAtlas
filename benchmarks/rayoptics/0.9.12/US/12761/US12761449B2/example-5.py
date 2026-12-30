"""Miniature camera lens, 10 elements, 6.76 mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (-5.2, 0.013, -0.0053, 0.0033, -0.0025, 0.0011, -0.00029, 0.0, 0.0),
    3: (-11.0, 0.011, -0.019, 0.019, -0.013, 0.0055, -0.0016, 0.0, 0.0),
    4: (-4.8, -0.0015, -0.005, 0.013, -0.012, 0.0067, -0.0023, 0.0, 0.0),
    5: (99.0, 0.0078, -0.037, 0.046, -0.033, 0.015, -0.0042, 0.0, 0.0),
    6: (23.0, 0.01, -0.051, 0.07, -0.053, 0.026, -0.008, 0.0, 0.0),
    7: (4.6, -0.0054, -0.02, 0.028, -0.018, 0.0066, -0.00095, 0.0, 0.0),
    8: (-5.6, -0.0023, 0.00024, -0.0023, 0.0047, -0.0039, 0.0017, 0.0, 0.0),
    9: (-26.0, -0.0019, 0.0021, -0.0061, 0.0091, -0.0078, 0.0038, 0.0, 0.0),
    10: (12.0, 0.006, -0.032, 0.059, -0.061, 0.04, -0.016, -0.001, -0.001),
    11: (10.0, 0.007, -0.02, 0.04, -0.03, 0.01, -0.003, 0.0, 0.0),
    12: (35.0, -0.02, -0.02, 0.034, -0.035, 0.024, -0.011, -0.001, -0.001),
    13: (-60.0, -0.03, -0.037, 0.099, -0.12, 0.077, -0.031, -0.001, -0.001),
    14: (-180.0, -0.074, -0.0042, 0.11, -0.14, 0.09, -0.034, -0.001, -0.001),
    15: (55.0, -0.12, 0.1, -0.072, 0.032, -0.0092, 0.0018, 0.0, 0.0),
    16: (4.3, -0.0084, 0.076, -0.091, 0.052, -0.017, 0.0036, 0.0, 0.0),
    17: (2.0, -0.001, 0.01, -0.01, 0.004, -0.001, 0.0002, 0.0, 0.0),
    18: (-7.0, 0.0067, -0.022, 0.013, -0.0048, 0.001, -0.00014, 0.0, 0.0),
    19: (-15.0, 0.024, -0.019, 0.0075, -0.0019, 0.00031, -3.3e-05, 0.0, 0.0),
    20: (35.0, -0.057, 0.012, -0.0013, 5.7e-05, 1.8e-06, -3.4e-07, 0.0, 0.0),
    21: (-7.0, -0.04, 0.009, -0.001, 0.0001, -9e-06, 3e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (3.11, 0.36, 1.543),
    (3.21, 0.07, None),
    (3.05, 1.0, 1.543),
    (47.78, 0.05, None),  # 5
    (14.88, 0.25, 1.64),
    (4.52, 0.15, None),
    (5.27, 0.51, 1.535),
    (10.33, 0.38, None),
    (-11.14, 0.32, 1.671),  # 10
    (-11.22, 0.26, None),
    (29.83, 0.25, 1.671),
    (15.17, 0.23, None),
    (99.98, 0.52, 1.497),
    (22.1, 0.21, None),  # 15
    (-7.12, 0.34, 1.615),
    (-8.16, 0.13, None),
    (2.42, 0.45, 1.543),
    (4.55, 1.44, None),
    (34.18, 0.42, 1.535),  # 20
    (3.2, 0.5, None),
    (0.0, 0.21, 1.516),
    (0.0, 0.25, None),  # 23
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
