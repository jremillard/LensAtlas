"""Telephoto lens, 7 elements, 19.19 mm, f/3.146. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.96  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.0562, -1.03e-16, 2.1e-16, -1.89e-16, 9.61e-17, -2.95e-17, 5.53e-18, -6.12e-19, 3.68e-20, -9.22e-22),
    5: (9.56, 0.00694, -0.00151, 0.000261, -4.26e-05, 5.9e-06, -5.11e-07, 2.46e-08, -6.08e-10, 6.01e-12),
    6: (45.7, 0.00961, -0.00173, 0.000474, -0.000303, 0.000106, -2.07e-05, 2.34e-06, -1.44e-07, 3.7e-09),
    7: (-5.21, 0.00907, -0.00023, 0.000193, -0.000976, 0.000457, -9.85e-05, 1.16e-05, -7.35e-07, 1.97e-08),
    8: (-15.5, 0.00788, 0.00109, -0.00113, 0.000167, 1.51e-05, -6.06e-06, 6.05e-07, -2.62e-08, 4.25e-10),
    9: (10.6, 0.00487, -0.000194, 0.001, -0.000299, 3.86e-05, -2.67e-06, 1.04e-07, -2.14e-09, 1.82e-11),
    10: (17.0, -0.00916, 0.000546, 0.00077, -0.00053, 0.000147, -2.07e-05, 9.74e-07, 6.21e-08, -5.54e-09),
    11: (59.0, 3.12e-15, -1.82e-14, 3.69e-14, -3.92e-14, 2.53e-14, -1.03e-14, 2.59e-15, -3.66e-16, 2.21e-17),
    12: (-0.331, 0.0369, -0.0039, 0.000355, -2.04e-05, 7.4e-07, -1.7e-08, 2.42e-10, -1.96e-12, 7.02e-15),
    13: (-0.689, 0.0312, -0.00331, 0.000121, -2.31e-06, 2.6e-08, -1.79e-10, 7.44e-13, -2.22e-15, 3.02e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 4.0, 1.722),  # 1
    (0.0, 4.0, 1.722),
    (0.0, 0.5, None),
    (3.9156, 2.2691, 1.536),
    (-15.1821, 0.03, None),  # 5
    (-34.1363, 0.6512, 1.667),
    (-36.2524, 0.2068, None),
    (-5.5565, 0.3, 1.645),
    (7.5663, 0.4942, None),
    (9.5108, 1.0, 1.667),  # 10
    (-18.7957, 0.3891, None),
    (-2.4862, 0.3, 1.536),
    (-3.6938, 3.0, None),
    (0.0, 0.21, 1.518),
    (0.0, 8.4226, None),  # 15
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
