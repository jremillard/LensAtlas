"""Zoom lens, 9 elements, 7.47 to 21.11 mm, f/2.8 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.37  # no value depends on it

POSITIONS = {  # d2, d8, d9, d17, d21
    1: (2.142, 18.688, 10.541, 7.109, 0.000308),
    2: (11.85, 8.981, 2.223, 15.427, 0.00015),
    3: (11.747, 9.084, 0.963, 16.687, 0.000212),
}

ASPHERES = {  # surface: K, A4, A6
    10: (-1.0, -1.524e-05, -3.662e-07),
    16: (-1.0, -0.0001465, -2.765e-06),
}  # fmt: skip


def rows(d2, d8, d9, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (30.104, 5.471, 1.48749),  # 1
        (1165.916, d2, None),
        (28.004, 1.4, 1.834),
        (9.984, 4.036, None),
        (-25.841, 1.4, 1.804),  # 5
        (14.427, 2.198, None),
        (19.321, 2.601, 1.80518),
        (-131.192, d8, None),
        (0.0, d9, None),
        (11.897, 2.8, 1.6691),  # 10
        (483.24, 0.1, None),
        (9.679, 2.9, 1.48749),
        (-63.43, 0.1, None),
        (27.029, 1.3, 1.80518),
        (6.763, 2.577, None),  # 15
        (15.397, 2.3, 1.6691),
        (18.175, d17, None),
        (73.642, 2.2, 1.75),
        (-43.715, 3.674, None),
        (0.0, 1.4, 1.51633),  # 20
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
