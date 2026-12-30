"""Zoom lens, 4 elements, 5.3 to 16 mm, f/2.71 to 2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.26  # no value depends on it

POSITIONS = {  # d2, d4, d5, d7, d9, d12
    1: (1.9213, 47.12811, 4.22036, 2.81446, 3.53461, 7.052732),
    2: (20.95812, 28.12274, 3.81721, 2.68642, 4.19918, 6.897587),
    3: (39.02161, 10.00368, 2.14906, 3.53147, 6.58813, 5.367176),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.7325952, 1.517283e-05, -2.702726e-07, 1.789347e-09, -4.480393e-12),
    6: (32.72755, -2.146373e-05, -4.704492e-05, 8.698911e-06, -3.794002e-07),
    10: (74.06183, -5.336351e-08, -3.092109e-09, 1.009923e-10, 0.0),
}  # fmt: skip


def rows(d2, d4, d5, d7, d9, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (48.219433, 6.944078, 1.517277),  # 1
        (212.231179, d2, None),
        (-143.65686, 2.134578, 1.582672),
        (17.998891, d4, None),
        (0.0, d5, None),  # 5
        (-23.185153, 8.328745, 1.51633),
        (-9.7073, d7, None),
        (25.5867, 4.434599, 1.51633),
        (-19.609329, d9, None),
        (87560.744, 0.0, 1001.0),  # 10
        (0.0, 1.5, 1.49241),
        (0.0, d12, None),  # 12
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
