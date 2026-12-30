"""Miniature camera lens, 10 elements, 6.63 mm, f/1.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (-5.2, 0.013, -0.0065, 0.0047, -0.0032, 0.0012, -0.00027, 0.0, 0.0),
    3: (-11.0, 0.011, -0.023, 0.025, -0.018, 0.0087, -0.0027, 0.0, 0.0),
    4: (-4.8, -0.0045, 0.0058, -0.0032, 0.0012, 0.00027, -0.00035, 0.0, 0.0),
    5: (99.0, 0.006, -0.031, 0.036, -0.024, 0.0099, -0.0027, 0.0, 0.0),
    6: (23.0, 0.013, -0.063, 0.094, -0.078, 0.041, -0.014, 0.0, 0.0),
    7: (4.6, -0.0048, -0.025, 0.038, -0.028, 0.011, -0.0019, 0.0, 0.0),
    8: (-5.6, 0.0048, -0.034, 0.07, -0.081, 0.056, -0.024, -0.001, -0.001),
    9: (-26.0, -0.0095, 0.033, -0.067, 0.08, -0.057, 0.025, 0.001, 0.001),
    10: (11.0, 0.0065, -0.032, 0.054, -0.053, 0.033, -0.013, 0.0, 0.0),
    11: (10.0, 0.007, -0.02, 0.04, -0.03, 0.01, -0.003, 0.0, 0.0),
    12: (57.0, -0.021, -0.011, 0.012, -0.011, 0.0082, -0.0051, 0.0, 0.0),
    13: (-64.0, -0.029, -0.041, 0.11, -0.12, 0.082, -0.032, -0.001, -0.001),
    14: (-3000.0, -0.073, -0.011, 0.12, -0.15, 0.1, -0.037, -0.001, -0.001),
    15: (51.0, -0.12, 0.11, -0.078, 0.036, -0.011, 0.0022, 0.0, 0.0),
    16: (4.4, -0.0077, 0.075, -0.09, 0.052, -0.017, 0.0036, 0.0, 0.0),
    17: (1.0, -0.001, 0.009, -0.009, 0.004, -0.001, 0.0002, 0.0, 0.0),
    18: (-6.9, 0.0082, -0.024, 0.014, -0.0051, 0.0011, -0.00014, 0.0, 0.0),
    19: (-15.0, 0.024, -0.019, 0.0071, -0.0018, 0.00029, -3e-05, 0.0, 0.0),
    20: (35.0, -0.056, 0.012, -0.0013, 5.8e-05, 1.7e-06, -3.3e-07, 0.0, 0.0),
    21: (-7.0, -0.04, 0.009, -0.001, 0.0001, -9e-06, 4e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (3.11, 0.36, 1.497),
    (3.13, 0.07, None),
    (2.97, 1.0, 1.543),
    (38.96, 0.08, None),  # 5
    (13.85, 0.26, 1.64),
    (4.52, 0.13, None),
    (5.21, 0.51, 1.497),
    (9.95, 0.37, None),
    (-12.36, 0.3, 1.671),  # 10
    (-11.97, 0.25, None),
    (32.0, 0.24, 1.671),
    (16.93, 0.25, None),
    (316.51, 0.51, 1.543),
    (22.2, 0.21, None),  # 15
    (-7.18, 0.33, 1.615),
    (-8.28, 0.11, None),
    (2.33, 0.45, 1.543),
    (4.55, 1.44, None),
    (34.29, 0.42, 1.535),  # 20
    (3.47, 0.5, None),
    (0.0, 0.21, 1.516),
    (0.0, 0.22, None),  # 23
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
