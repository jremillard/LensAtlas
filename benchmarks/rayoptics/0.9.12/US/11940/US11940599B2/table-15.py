"""Telephoto lens, 7 elements, 19.36 mm, f/4.841. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.97  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (0.181, 1.41e-15, -7.68e-15, 1.64e-14, -1.84e-14, 1.21e-14, -4.79e-15, 1.13e-15, -1.46e-16, 7.91e-18),
    5: (31.3, 0.00781, -0.00158, 0.00014, 4.92e-06, -1.77e-06, 1.27e-07, -4.11e-09, 5.95e-11, -2.72e-13),
    6: (25.1, 0.0109, 0.00617, -0.00974, 0.00568, -0.00189, 0.000365, -3.77e-05, 1.61e-06, -1.72e-09),
    7: (59.0, 0.0106, 0.0197, -0.0247, 0.0119, -0.00332, 0.00064, -0.000136, 2.99e-05, -3.04e-06),
    8: (-1.61, 0.0345, -0.00807, -0.0108, 0.0078, -0.0023, 0.000361, -3.14e-05, 1.4e-06, -2.47e-08),
    9: (10.7, 0.0302, -0.0244, 0.00683, -0.00095, 7.03e-05, -2.4e-06, -4.78e-09, 2.7e-09, -5.49e-11),
    10: (18.0, -0.0032, -0.0051, 0.00311, -0.00273, 0.00114, -0.00032, 6.28e-05, -7.09e-06, 3.29e-07),
    11: (36.2, -1.85e-14, 1.98e-13, -8.29e-13, 1.84e-12, -2.44e-12, 1.98e-12, -9.73e-13, 2.63e-13, -3.02e-14),
    12: (-0.375, 0.0293, -0.00255, 0.000228, -1.39e-05, 5.45e-07, -1.38e-08, 2.18e-10, -2.44e-12, 6.3e-14),
    13: (2.57, 0.0271, -0.00122, 2.84e-05, -3.89e-07, 3.28e-09, -1.79e-11, 3.68e-13, -7.63e-14, 7.9e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 2.6, 1.722),  # 1
    (0.0, 2.6, 1.722),
    (0.0, 1.1, None),
    (3.4313, 1.8523, 1.536),
    (-15.6313, 0.0753, None),  # 5
    (-25.2389, 0.3, 1.667),
    (18.8339, 0.2082, None),
    (-10.2055, 0.3, 1.645),
    (5.4763, 0.1464, None),
    (6.9389, 0.96, 1.667),  # 10
    (-11.2674, 0.4686, None),
    (-2.5067, 0.5853, 1.536),
    (-4.716, 3.0, None),
    (0.0, 0.21, 1.518),
    (0.0, 9.1716, None),  # 15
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
