"""Miniature camera lens, 10 elements, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (-5.2, 0.013, -0.0053, 0.0031, -0.0023, 0.00095, -0.00023, 0.0, 0.0),
    3: (-11.0, 0.011, -0.02, 0.021, -0.014, 0.0066, -0.0019, 0.0, 0.0),
    4: (-4.8, -0.0014, -0.0053, 0.013, -0.012, 0.0067, -0.0023, 0.0, 0.0),
    5: (99.0, 0.0068, -0.034, 0.04, -0.027, 0.011, -0.003, 0.0, 0.0),
    6: (23.2, 0.012, -0.055, 0.075, -0.058, 0.028, -0.0085, 0.0, 0.0),
    7: (4.6, -0.0059, -0.019, 0.027, -0.019, 0.0075, -0.0015, 0.0, 0.0),
    8: (-5.2, 0.013, -0.0053, 0.0031, -0.0023, 0.00095, -0.00023, 0.0, 0.0),
    9: (-5.6, 0.00033, -0.011, 0.019, -0.017, 0.0096, -0.0032, 0.0, 0.0),
    10: (-26.0, -0.0044, 0.01, -0.019, 0.022, -0.016, 0.0069, 0.0, 0.0),
    11: (12.0, 0.0048, -0.025, 0.043, -0.042, 0.025, -0.0092, 0.0, 0.0),
    12: (10.0, 0.007, -0.03, 0.04, -0.03, 0.02, -0.004, 0.0, 0.0),
    13: (50.0, -0.02, -0.022, 0.038, -0.042, 0.03, -0.014, -0.001, -0.001),
    14: (-64.0, -0.029, -0.039, 0.1, -0.12, 0.079, -0.031, -0.001, -0.001),
    15: (11.0, -0.076, -0.00022, 0.099, -0.13, 0.088, -0.033, -0.001, -0.001),
    16: (3.4, -0.0085, 0.076, -0.09, 0.052, -0.017, 0.0036, 0.0, 0.0),
    17: (2.0, -0.001, 0.01, -0.01, 0.004, -0.001, 0.0002, 0.0, 0.0),
    18: (-7.0, 0.0065, -0.022, 0.014, -0.005, 0.0011, -0.00015, 0.0, 0.0),
    19: (-15.0, 0.025, -0.019, 0.0073, -0.0018, 0.0003, -3.1e-05, 0.0, 0.0),
    20: (35.0, -0.057, 0.012, -0.0013, 5.9e-05, 1.6e-06, -3.3e-07, 0.0, 0.0),
    21: (-7.0, -0.04, 0.009, -0.001, 0.0001, -9e-06, 3e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (3.11, 0.36, 1.543),
    (3.2, 0.07, None),
    (3.04, 1.0, 1.543),
    (44.87, 0.05, None),  # 5
    (14.58, 0.25, 1.64),
    (4.52, 0.14, None),
    (5.26, 0.51, 1.497),
    (10.25, 0.37, None),
    (-11.26, 0.31, 1.671),  # 10
    (-11.15, 0.25, None),
    (31.0, 0.25, 1.671),
    (16.17, 0.22, None),
    (165.1, 0.51, 1.497),
    (22.05, 0.2, None),  # 15
    (-7.09, 0.33, 1.615),
    (-8.1, 0.12, None),
    (2.39, 0.45, 1.543),
    (4.52, 1.44, None),
    (34.24, 0.42, 1.535),  # 20
    (3.27, 0.5, None),
    (0.0, 0.21, 1.516),
    (0.0, 0.32, None),  # 23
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
