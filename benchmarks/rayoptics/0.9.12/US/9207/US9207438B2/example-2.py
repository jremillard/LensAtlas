"""Zoom lens, 17 elements, 18.6 to 193.3 mm, f/3.45 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d11, d13, d19, d24, d31
    1: (1.19, 2.12, 27.13, 2.5, 7.55, 41.448394),
    2: (30.52, 3.67, 12.86, 8.11, 1.94, 58.901262),
    3: (53.84, 10.03, 2.5, 9.46, 0.59, 73.631723),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.80273e-06, 2.12313e-09, 4.28129e-11, 1.22741e-13),
    12: (0.0, 7.39991e-06, 9.48141e-09, 2.1077e-11, 3.36651e-13),
    31: (0.0, 1.94025e-05, 4.76423e-09, 3.78784e-10, -1.17111e-12),
}  # fmt: skip


def rows(d5, d11, d13, d19, d24, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (153.678, 2.0, 1.8061),  # 1
        (53.1, 9.17, 1.497),
        (-403.597, 0.15, None),
        (51.417, 6.86, 1.60311),
        (312.464, d5, None),  # 5
        (204.094, 1.2, 1.83481),
        (16.037, 5.88, None),
        (-60.806, 0.9, 1.7725),
        (35.697, 0.15, None),
        (29.006, 6.15, 1.84666),  # 10
        (-34.331, d11, None),
        (-24.478, 0.85, 1.816),
        (6538.582, d13, None),
        (0.0, 0.59, None),
        (46.351, 3.05, 1.618),  # 15
        (-50.401, 0.15, None),
        (25.007, 0.9, 1.80518),
        (14.752, 4.42, 1.48749),
        (-139.568, d19, None),
        (-44.487, 0.7, 1.713),  # 20
        (14.943, 2.45, 1.8061),
        (60.441, 2.66, None),
        (-21.786, 1.1, 1.83481),
        (-39.714, d24, None),
        (49.77, 5.22, 1.497),  # 25
        (-27.557, 0.2, None),
        (35.444, 5.76, 1.5924),
        (-62.293, 1.3, 1.83481),
        (32.446, 1.0, None),
        (52.468, 2.96, 1.58313),  # 30
        (-102.383, d31, None),  # 31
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
