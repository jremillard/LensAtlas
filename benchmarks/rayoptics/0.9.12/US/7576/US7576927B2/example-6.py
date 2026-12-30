"""Zoom lens, 8 elements, 6.62 to 31.89 mm, f/3.92 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d6, d13, d15
    1: (0.73, 15.64, 3.95, 4.19),
    2: (5.82, 8.03, 8.3, 5.74),
    3: (11.62, 1.77, 13.29, 8.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (6.46, -7.11455e-05, 9.92243e-07, -2.57596e-08, 2.75332e-10),
    2: (-75.251, -6.96671e-05, 3.92426e-06, -7.28205e-08, 1.0113e-09),
    3: (1.78, 0.000448246, -5.92149e-06, -8.87324e-09, 7.59263e-10),
    4: (-0.71, 0.000431579, 1.04177e-05, -1.68802e-07, -8.56841e-09),
    8: (-0.629, -0.000225414, 5.08977e-05, -1.23925e-05, 1.04393e-06),
}  # fmt: skip


def rows(d2, d6, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (22.609, 3.26, 1.497),  # 1
        (-48.382, d2, None),
        (-20.525, 0.75, 1.8061),
        (6.299, 1.53, None),
        (8.878, 1.7, 1.92286),  # 5
        (15.03, d6, None),
        (0.0, -0.2, None),
        (6.91, 1.3, 1.7432),
        (-48.33, 0.62, None),
        (6.353, 1.98, 1.51742),  # 10
        (10.77, 0.01, 1.56384),
        (10.77, 0.5, 1.92286),
        (3.87, d13, None),
        (13.758, 2.1, 1.7204),
        (-90.822, d15, None),  # 15
        (0.0, 0.81, 1.54771),
        (0.0, 0.57, None),
        (0.0, 0.47, 1.51633),
        (0.0, 0.63, None),  # 19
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
