"""Zoom lens, 10 elements, 2.66 to 65.63 mm, f/1.85 to 4.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.13  # no value depends on it

POSITIONS = {  # d5, d11, d16, d19, d21
    1: (0.6, 16.9, 6.2, 5.4, 1.261194),
    2: (11.66, 5.84, 3.1, 8.5, 1.270613),
    3: (16.4, 1.1, 9.39, 2.21, 1.329176),
}

ASPHERES = {  # surface: K, A5, A6, A7, A8, A9
    13: (-0.860045, -7.27199e-06, 0.0, 1.79924e-06, 0.0, -3.91808e-08),
    14: (-21.0746, 1.56572e-05, 0.0, 8.27373e-07, 0.0, -1.75531e-08),
}  # fmt: skip


def rows(d5, d11, d16, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (25.805, 0.95, 1.92286),  # 1
        (16.574, 3.41, 1.696797),
        (-12275.062, 0.2, None),
        (15.199, 1.35, 1.882997),
        (21.967, d5, None),  # 5
        (20.561, 0.55, 1.882997),
        (3.432, 1.89, None),
        (-11.259, 0.5, 1.712995),
        (19.044, 0.5, None),
        (7.621, 1.29, 1.92286),  # 10
        (15.575, d11, None),
        (0.0, 1.1, None),
        (9.622, 2.53, 1.583126),
        (-24.658, 0.49, None),
        (8.822, 0.6, 1.84666),  # 15
        (6.574, d16, None),
        (15.045, 2.68, 1.696797),
        (-5.495, 0.5, 1.84666),
        (-12.002, d19, None),
        (0.0, 2.13, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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
