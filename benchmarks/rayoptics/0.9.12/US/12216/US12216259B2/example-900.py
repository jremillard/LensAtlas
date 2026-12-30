"""Folded telephoto lens for phones, 14.1 mm F/2.45, example 900. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 555.0  # nm
STOP = 1
EPD = 0.72  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, -0.000385, -1.13e-05, -2.76e-06, -9.98e-08, -5.82e-10, 7.38e-10, -1.79e-10),
    3: (0.0, 0.000843, -5.11e-05, -4.46e-07, 2.27e-07, -8.02e-09, -1.13e-09, 6.18e-11),
    4: (0.0, -0.00117, 1.34e-06, -2.87e-06, 1.51e-06, 1.92e-07, -6.49e-09, -1.47e-09),
    5: (0.0, 0.00258, 1.86e-05, 6.27e-05, 8.43e-06, 2.83e-07, 1.11e-07, -2.77e-08),
    6: (0.0, 0.00292, -0.00035, 5.1e-05, 7.31e-06, 1.28e-06, -1.04e-07, -1.23e-08),
    7: (0.0, 0.000939, -0.000177, -2.83e-05, 3.52e-06, 8.01e-07, 5.64e-07, -6.36e-08),
    8: (0.0, 0.00143, -0.00061, -0.000144, -1.32e-05, -2.77e-06, -5.16e-07, 9.1e-08),
    9: (0.0, -0.00391, -0.000405, 1.55e-05, -1.41e-06, -1.75e-06, -4.88e-07, 5.63e-08),
    10: (0.0, -0.00293, -0.00051, 0.000228, 3.56e-05, 9.7e-07, -9.49e-07, 4.3e-08),
    11: (0.0, 0.00567, -0.000418, 9.28e-05, 1.35e-05, -9.57e-07, 9.48e-07, -1.14e-07),
    12: (0.0, -0.0035, -0.000708, 0.000545, -0.0002, -1.59e-05, 7.95e-06, -4.71e-07),
    13: (0.0, -0.0121, 0.000904, -9.24e-05, -7.71e-06, -5.1e-06, 9.72e-07, -3.87e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -1.246, None),  # 1
    (3.981, 1.941, 1.48),
    (-44.268, 1.288, None),
    (23.035, 0.281, 1.61),
    (4.224, 0.02, None),  # 5
    (3.832, 0.531, 1.53),
    (4.684, 1.504, None),
    (43.147, 0.869, 1.66),
    (-5.655, 0.018, None),
    (-9.456, 0.238, 1.61),  # 10
    (12.423, 3.16, None),
    (-3.038, 1.058, 1.53),
    (-5.57, 0.941, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.35, None),  # 15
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
