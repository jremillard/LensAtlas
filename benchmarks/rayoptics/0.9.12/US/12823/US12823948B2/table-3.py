"""Telephoto lens, 8 elements, 21 mm, f/2.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-4.75, 0.00125, 4.31e-06, -1.2e-06, 5.12e-07, -9.41e-08, 1.04e-08, -6.68e-10, 2.32e-11, -3.36e-13),
    3: (10.7, 0.000356, 6.5e-06, 4.46e-07, -1.93e-07, 2.68e-08, -1.98e-09, 7.34e-11, -1.31e-12, 9.01e-15),
    7: (0.878, -0.00151, -0.000261, 0.000101, -5.48e-05, 1.86e-05, -4.16e-06, 5.67e-07, -4.32e-08, 1.39e-09),
    8: (-4.58, 0.00521, -0.00211, 0.000808, -0.000229, 4.47e-05, -5.77e-06, 4.34e-07, -1.44e-08, 3.81e-11),
    9: (0.412, -0.000147, 5.49e-05, 1.07e-05, 2.02e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.12, -0.0062, 0.00251, -0.00107, 0.000423, -0.000124, 2.92e-05, -4.73e-06, 4.57e-07, -2.01e-08),
    11: (52.1, 0.000403, 4.71e-05, 1.57e-05, 1.24e-05, -6.64e-07, 0.0, 0.0, 0.0, 0.0),
    12: (76.1, 0.00082, 0.000418, 1.91e-05, -2.63e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-11.3, 0.000429, 0.00121, -0.000123, -2.23e-05, 5.11e-06, -4.09e-07, 1.64e-08, -3.34e-10, 2.74e-12),
    14: (-0.51, 0.00279, -0.000212, -0.000202, 2.81e-05, -3.48e-06, 1.01e-06, -1.35e-07, 7.47e-09, -1.48e-10),
    15: (0.0, -0.00335, -0.00115, -0.000198, 2.95e-05, -1.09e-06, 0.0, 0.0, 0.0, 0.0),
    16: (8.68, -0.008, -0.000317, -2.18e-05, 1.01e-05, -1.06e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (9.365, 1.286, 1.535),
    (15.772, 1.414, None),
    (0.0, 3.0, 1.717),
    (0.0, 3.0, 1.717),  # 5
    (0.0, 2.631, None),
    (4.477, 1.793, 1.535),
    (-18.402, 0.28, None),
    (-13.3, 0.292, 1.614),
    (3.892, 0.511, None),  # 10
    (23.464, 1.743, 1.544),
    (22.018, 0.361, None),
    (22.487, 1.468, 1.66),
    (-6.776, 0.146, None),
    (-95.19, 1.452, 1.639),  # 15
    (8.957, 5.392, None),
    (0.0, 0.21, 1.518),
    (0.0, 3.225, None),  # 18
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
