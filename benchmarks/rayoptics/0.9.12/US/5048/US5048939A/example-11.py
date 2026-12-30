"""Zoom lens, 11 elements, 9 to 49.6 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d21, d23
    1: (0.57, 16.8, 5.53, 3.98, 11.02, 5.033755),
    2: (16.19, 1.99, 4.72, 3.74, 11.26, 5.039901),
    3: (19.13, 2.72, 1.05, 3.4, 11.6, 5.04614),
    4: (0.57, 16.8, 5.53, 3.96, 11.04, 5.034925),
    5: (16.19, 1.99, 4.72, 3.49, 11.51, 5.056748),
    6: (19.13, 2.72, 1.05, 2.81, 12.19, 5.072998),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-7.3127, -4.0758e-05, -1.2858e-07, -1.35e-10, -3.1057e-11),
    21: (-0.3142, 1.5319e-05, -1.8797e-07, -5.4387e-09, 5.6243e-12),
}  # fmt: skip


def rows(d5, d10, d12, d15, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (59.28, 0.9, 1.8467),  # 1
        (32.13, 5.86, 1.5891),
        (-103.7, 0.2, None),
        (25.88, 3.34, 1.5891),
        (59.08, d5, None),  # 5
        (24.44, 0.85, 1.7432),
        (10.46, 3.54, None),
        (-16.34, 0.85, 1.7432),
        (12.18, 2.7, 1.8467),
        (383.8, d10, None),  # 10
        (-17.44, 0.85, 1.7352),
        (-83.33, d12, None),
        (23.6, 3.19, 1.5891),
        (-29.84, 0.8, None),
        (0.0, d15, None),  # 15
        (18.15, 3.76, 1.713),
        (-64.61, 0.2, None),
        (130.4, 0.85, 1.8052),
        (11.64, 1.43, None),
        (22.68, 3.95, 1.5891),  # 20
        (-18.1, d21, None),
        (0.0, 2.76, 1.5231),
        (0.0, d23, None),  # 23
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
