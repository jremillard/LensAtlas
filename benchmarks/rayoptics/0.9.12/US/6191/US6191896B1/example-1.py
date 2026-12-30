"""Zoom lens, 7 elements, 4.4 to 11 mm, f/2.8 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13, d15
    1: (7.6, 0.7, 2.76, 0.8, 2.432832),
    2: (2.81, 1.69, 1.77, 3.12, 2.40032),
    3: (0.8, 2.7, 0.76, 5.6, 2.294519),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.000563361, 0.000101188, -9.39305e-06, 6.48529e-07),
    13: (0.0, 0.00355744, 0.000124089, -3.06263e-05, 3.52594e-06),
}  # fmt: skip


def rows(d4, d9, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (27.996, 1.0, 1.697),  # 1
        (3.798, 1.63, None),
        (10.988, 1.32, 1.847),
        (11.517, d4, None),
        (17.311, 1.77, 1.529228),  # 5
        (-9.337, 0.2, None),
        (4.82, 1.48, 1.4949),
        (37.917, 0.7, None),
        (0.0, d9, None),
        (-14.774, 1.0, 1.815942),  # 10
        (15.902, d11, None),
        (5.913, 1.34, 1.487),
        (-225.564, d13, None),
        (0.0, 3.0, 1.51633),
        (0.0, d15, None),  # 15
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
