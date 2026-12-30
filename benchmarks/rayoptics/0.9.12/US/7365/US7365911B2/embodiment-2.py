"""Zoom lens, 12 elements, 6.45 to 42.85 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d16, d20, d22, d28
    1: (0.589, 15.834, 9.813, 3.861, 5.164, 0.635833),
    2: (8.36, 8.063, 4.084, 5.905, 8.851, 0.620519),
    3: (15.023, 1.4, 0.7, 8.513, 9.627, 0.607217),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, -5.0244e-05, -1.5307e-06, 1.285e-07, -4.0856e-09, 0.0),
    15: (0.0, -5.5905e-05, -6.0911e-07, 8.734e-08, -2.9149e-09, 0.0),
    20: (2.3816e-10, 0.00061836, 1.1095e-05, 2.4367e-09, 2.0725e-08, 0.0),
    21: (0.0, -0.00036524, 3.1197e-06, 5.6824e-07, 0.0, 0.0),
    22: (0.0, -0.0006487, 1.3313e-05, 8.978e-07, 0.0, 0.0),
    23: (0.0, -0.0014557, 2.2915e-05, 6.0145e-07, -1.412e-08, -5.3338e-09),
    24: (0.0, -0.0019963, 0.00011688, -4.1738e-06, 4.4477e-08, -1.9095e-09),
}  # fmt: skip


def rows(d8, d13, d16, d20, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (94.007, 0.6, 1.84666),  # 1
        (17.005, 1.75, None),
        (0.0, 12.55, 1.90366),
        (0.0, 0.2, None),
        (49.046, 1.63, 1.497),  # 5
        (-41.063, 0.2, None),
        (28.035, 1.75, 1.7725),
        (-61.414, d8, None),
        (-51.589, 0.55, 1.834),
        (9.772, 1.41, None),  # 10
        (-11.698, 0.5, 1.7725),
        (15.775, 1.43, 1.92286),
        (-29.69, d13, None),
        (0.0, 0.6, None),
        (13.913, 1.47, 1.58913),  # 15
        (58.613, d16, None),
        (7.916, 2.26, 1.497),
        (12.587, 3.15, 1.92286),
        (6.371, 3.12, 1.58313),
        (927.306, d20, None),  # 20
        (14.888, 2.18, 1.607),
        (6.584, d22, None),
        (106.993, 2.21, 1.53175),
        (-11.545, 0.2, None),
        (0.0, 1.48, 1.51633),  # 25
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),
        (0.0, d28, None),  # 28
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
