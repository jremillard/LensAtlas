"""Zoom lens, 16 elements, 24.78 to 67.7 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20, d25, d28
    1: (48.16, 1.35, 16.6, 1.5, 42.038142),
    2: (9.18, 20.98, 6.77, 14.05, 41.992563),
    3: (1.85, 28.94, 1.6, 24.18, 42.041014),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.1897, 3.9947e-06, -1.0319e-09, 7.4218e-12, -1.072e-14, 6.806e-18),
    7: (-1.2229, -1.1042e-07, -4.2572e-10, 2.1178e-12, -2.0591e-15, 0.0),
    25: (-10.5432, 3.2539e-06, 1.1325e-09, 4.9837e-12, -8.3197e-15, 0.0),
}  # fmt: skip


def rows(d6, d14, d20, d25, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (148.55, 3.2, 1.744429),  # 1
        (26.69, 15.05, None),
        (-140.0, 2.2, 1.618),
        (170.0, 0.2, None),
        (59.74, 4.0, 1.86074),  # 5
        (96.63, d6, None),
        (58.54, 0.09, 1.55389),
        (60.61, 5.13, 1.816),
        (-4381.42, 8.35, None),
        (79.18, 1.54, 1.84666),  # 10
        (30.73, 8.0, 1.456),
        (-637.46, 7.59, None),
        (59.59, 4.84, 1.882997),
        (-925.95, d14, None),
        (0.0, 1.65, None),  # 15
        (-468.53, 3.0, 1.86074),
        (-41.13, 1.15, 1.729157),
        (58.99, 3.13, None),
        (-40.45, 1.15, 1.729157),
        (-129.43, d20, None),  # 20
        (249.89, 1.2, 1.84666),
        (61.26, 6.5, 1.497),
        (-33.18, 0.2, None),
        (499.94, 3.25, 1.4955),
        (-150.0, d25, None),  # 25
        (37.97, 4.8, 1.496999),
        (337.67, 1.4, 1.805181),
        (69.31, d28, None),  # 28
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
