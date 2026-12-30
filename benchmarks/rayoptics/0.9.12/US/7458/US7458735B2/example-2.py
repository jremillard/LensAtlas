"""Zoom lens, 12 elements, 7.99 to 45.212 mm, f/3.77 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.4  # no value depends on it

POSITIONS = {  # d8, d13, d22, d26
    1: (0.649, 11.166, 0.8, 1.034352),
    2: (7.284, 6.008, 9.075, 1.06603),
    3: (14.915, 0.95, 9.769, 1.072508),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -6.77992e-05, 9.60588e-07, 4.13441e-08, -4.62627e-09),
    15: (0.0, -0.000129121, 9.18473e-07, -7.2781e-08, 3.0674e-09),
    21: (0.0, -0.00139665, 1.32784e-05, 1.22729e-06, 2.16702e-08),
    22: (0.0, -0.000970325, 1.64975e-05, 3.44137e-08, 1.71822e-08),
    23: (0.0, -3.77574e-05, 8.90186e-06, -1.92777e-06, 4.71924e-08),
    24: (0.0, 0.000299131, 1.06399e-05, -2.72717e-06, 6.27614e-08),
}  # fmt: skip


def rows(d8, d13, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (47.775, 0.8, 1.92286),  # 1
        (20.558, 2.45, None),
        (0.0, 14.0, 1.883),
        (0.0, 0.1, None),
        (36.725, 1.91, 1.63854),  # 5
        (-42.803, 0.1, None),
        (21.43, 1.657, 1.497),
        (286.719, d8, None),
        (-382.266, 0.8, 1.7725),
        (7.035, 2.0, None),  # 10
        (-7.645, 0.7, 1.5168),
        (12.557, 1.502, 1.84666),
        (-59.208, d13, None),
        (0.0, 1.0, None),
        (7.807, 2.332, 1.58913),  # 15
        (-8.642, 0.7, 1.835),
        (-24.972, 5.77, None),
        (9.133, 3.44, 1.48749),
        (-5.326, 0.7, 1.8061),
        (54.405, 4.24, None),  # 20
        (-15.211, 2.803, 1.607),
        (-18.73, d22, None),
        (19.006, 2.65, 1.53048),
        (467.395, 3.47, None),
        (0.0, 0.5, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
