"""Zoom lens, 6 elements, 4.41 to 8.42 mm, f/2.88 to 3.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (9.28, 1.85, 3.6, 0.9900821),
    2: (4.94, 2.97, 4.78, 0.99155),
    3: (1.84, 3.44, 6.62, 0.9822886),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.96126, 0.00335138, -7.71219e-05, 9.68668e-07, 1.6684e-08),
    6: (-0.0107763, -0.000666938, -9.9411e-05, -7.73302e-06, 7.39438e-08),
    9: (0.0, 0.00549272, 0.0003911, -6.17978e-05, 2.81159e-05),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (150.907, 1.2, 1.80238),  # 1
        (3.48, 1.5, None),
        (7.119, 1.6, 1.84666),
        (28.495, d4, None),
        (0.0, 0.7, None),  # 5
        (3.706, 2.0, 1.7433),
        (-14.268, 0.2, None),
        (-99.475, 0.7, 1.83243),
        (3.907, d9, None),
        (24.465, 1.4, 1.48749),  # 10
        (-7.584, d11, None),
        (0.0, 2.5, 1.51633),
        (0.0, d13, None),  # 13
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
