"""Projection zoom lens, 21 elements, -9.214 mm, f/2.784. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.46  # no value depends on it

POSITIONS = {  # d20, d28, d39
    1: (22.465, 34.449, 8.614),
    2: (42.237, 14.336, 8.877),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.0686e-05, -4.7273e-08, 6.83e-11, -2.3234e-14),
    2: (0.0, 4.11008e-05, 2.0636e-08, 1.1054e-09, -5.8929e-12),
    3: (0.0, 2.1789e-05, -7.2106e-08, 4.4582e-11, 1.6739e-12),
    4: (0.0, 2.6836e-05, -7.2885e-07, 4.8972e-09, -2.234e-11),
    20: (0.0, 6.8036e-05, -2.1694e-07, 5.5164e-10, -5.4511e-13),
}  # fmt: skip


def rows(d20, d28, d39):
    """Surfaces 1 to 43: radius (0 is flat), thickness, index."""
    return [
        (35.369, 0.774, 1.487),  # 1
        (17.369, 4.423, None),
        (21.179, 0.85, 1.835),
        (10.784, 11.841, None),
        (-29.007, 0.65, 1.835),  # 5
        (30.813, 2.064, None),
        (267.289, 4.54, 1.762),
        (-30.978, 3.561, None),
        (62.244, 2.861, 1.808),
        (-92.345, 11.421, None),  # 10
        (22.885, 3.036, 1.487),
        (-46.171, 1.5, None),
        (82.795, 0.65, 1.762),
        (13.218, 0.572, None),
        (13.872, 3.536, 1.487),  # 15
        (-32.804, 17.959, None),
        (-11.188, 0.953, 1.487),
        (-16.906, 5.985, None),
        (32.56, 7.812, 1.487),
        (-30.052, d20, None),  # 20
        (49.177, 8.201, 1.734),
        (-100.943, 0.5, None),
        (52.372, 4.867, 1.804),
        (4915.533, 2.478, None),
        (-81.074, 0.65, 1.689),  # 25
        (28.796, 0.5, None),
        (20.391, 3.728, 1.755),
        (18.79, d28, None),
        (33.192, 5.329, 1.755),
        (-181.901, 0.5, None),  # 30
        (41.472, 3.896, 1.801),
        (-179.759, 0.843, None),
        (-90.214, 0.65, 1.808),
        (64.075, 16.976, None),
        (0.0, 7.043, None),  # 35
        (-10.693, 0.747, 1.808),
        (1883.106, 1.419, None),
        (-191.842, 13.27, 1.755),
        (-19.615, d39, None),
        (227.387, 3.636, 1.755),  # 40
        (-85.982, 0.5, None),
        (48.688, 3.753, 1.755),
        (180.2, 40.0, None),  # 43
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
print(json.dumps(out))
