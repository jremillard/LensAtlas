"""Zoom lens, 10 elements, 4.7997 to 13.9193 mm, f/2.544 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.24  # no value depends on it

POSITIONS = {  # d6, d13, d17, d19
    1: (14.39, 0.741, 8.555, 0.5111961),
    2: (7.741, 11.037, 4.908, 0.492423),
    3: (2.4, 20.534, 0.752, 0.5490692),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-5.775628, 0.0001078, 8.526e-07, -1.555e-08, 8.623e-11),
    8: (0.892077, -0.0009209, -3.718e-05, -2.418e-08, -1.703e-07),
    16: (0.0, 0.000913, 1.674e-05, 3.462e-06, -2.609e-08),
    17: (0.0, 0.001163, 4.338e-05, 4.831e-07, 3e-07),
}  # fmt: skip


def rows(d6, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-16.19959, 11.5, 1.53048),  # 1
        (0.0, 2.0, None),
        (-6.94605, 0.6, 1.77283),
        (-79.47022, 0.01, 1.514),
        (-79.47022, 4.932696, 1.816126),  # 5
        (-14.0335, d6, None),
        (0.0, 0.0, None),
        (5.72466, 3.940024, 1.592115),
        (50.7932, 0.01, 1.514),
        (50.79329, 0.6, 1.737847),  # 10
        (5.60823, 0.75164, None),
        (13.6623, 1.412774, 1.7522),
        (-26.26359, d13, None),
        (-8.38476, 0.8, 1.64952),
        (-18.00652, 0.1, None),  # 15
        (11.98366, 2.5, 1.522664),
        (-13.74814, d17, None),
        (0.0, 0.3, 1.48749),
        (0.0, d19, None),  # 19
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
