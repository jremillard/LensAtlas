"""Projection lens, 14 elements, 9.69 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.48  # no value depends on it

POSITIONS = {  # d6, d9, d27
    1: (19.11, 19.56, 0.008743775),
    2: (17.74, 20.93, 0.005305194),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.2, 0.00017410134, 1.9059695e-05, -6.0664608e-07, 3.2295799e-09, 1.1359322e-10, -3.4900522e-13, -1.8909618e-14, -1.5306522e-16, -3.6304208e-19, 7.3147531e-20, 0.0, 0.0, 0.0, 0.0),
    2: (-4.7978309, 0.00021492956, 9.754084e-06, -1.1179819e-07, -4.8224809e-09, -6.1257411e-11, 4.4967065e-13, 3.886747e-14, 6.2018531e-16, 8.2375063e-18, -4.7029737e-19, 0.0, 0.0, 0.0, 0.0),
    19: (-1.0, 0.0, 2.4744871e-05, -4.5095881e-06, 1.3202839e-07, 4.2298399e-08, -3.1032271e-09, -3.6449793e-11, 5.568972e-12, -1.360601e-14, 2.3799239e-15, 4.381364e-16, 5.5918097e-17, -6.7447336e-19, -3.7636315e-19),
    20: (-1.0, 0.0, 3.2854052e-05, -4.5377385e-06, 2.875988e-07, 3.4834088e-09, 6.8764609e-10, -2.2900046e-10, 1.0256457e-11, 2.263665e-14, 2.277678e-15, 1.3873957e-16, 1.5473371e-18, 8.6219366e-19, -1.9601112e-19),
}  # fmt: skip


def rows(d6, d9, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-71.425, 6.99, 1.491),  # 1
        (-418.207, 10.0, None),
        (36.837, 2.2, 1.5168),
        (23.804, 7.64, None),
        (132.082, 1.8, 1.84666),  # 5
        (17.168, d6, None),
        (-24.141, 1.5, 1.60311),
        (33.259, 6.0, 1.62004),
        (-34.18, d9, None),
        (40.226, 3.35, 1.84666),  # 10
        (-274.319, -1.0, None),
        (0.0, 6.48, None),
        (29.113, 1.2, 1.804),
        (17.242, 8.79, 1.48749),
        (-23.729, 1.5, 1.83481),  # 15
        (25.318, 0.1, None),
        (25.406, 8.01, 1.5168),
        (-30.116, 2.33, None),
        (700.861, 3.2, 1.51007),
        (-199.991, 2.48, None),  # 20
        (-116.906, 1.5, 1.84666),
        (28.134, 8.4, 1.497),
        (-43.413, 0.4, None),
        (49.433, 8.51, 1.497),
        (-35.443, 12.2, None),  # 25
        (0.0, 26.3, 1.51633),
        (0.0, d27, None),  # 27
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
