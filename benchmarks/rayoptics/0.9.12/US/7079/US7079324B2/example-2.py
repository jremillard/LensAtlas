"""Zoom projection lens, 18.4 to 30.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.92  # no value depends on it

POSITIONS = {  # d8, d10, d13, d15, d22
    1: (9.1171, 24.3229, 1.6669, 3.543, 0.9),
    2: (1.6, 0.6, 9.7022, 1.3552, 26.2922),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (49.23525, 5.08871e-05, -2.01623e-07, 5.9412e-10, -4.57829e-13, -2.81211e-15),
    4: (1.77287, 3.74608e-05, -2.49124e-07, 6.11018e-10, -1.31248e-12, -2.88279e-15),
    21: (-1.35444, -1.57784e-05, -8.08535e-09, 7.27328e-12, 1.42953e-14, 0.0),
    22: (-2.25517, -1.52235e-05, -8.49054e-09, 2.09653e-11, -1.04714e-13, 5.99474e-16),
}  # fmt: skip


def rows(d8, d10, d13, d15, d22):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (30.89556, 2.0, 1.84666),  # 1
        (16.25391, 7.2163, None),
        (111.48919, 3.2, 1.52996),
        (34.16444, 5.942, None),
        (-30.03606, 1.5, 1.497),  # 5
        (44.97378, 0.6576, None),
        (52.13529, 4.086, 1.69895),
        (-249.08891, d8, None),
        (85.3129, 4.0744, 1.834),
        (-84.49263, d10, None),  # 10
        (41.35398, 4.0486, 1.62588),
        (4880.52702, 14.3321, None),
        (0.0, d13, None),
        (-31.13904, 1.5, 1.7847),
        (-352.59772, d15, None),  # 15
        (-185.1227, 1.5, 1.834),
        (26.58768, 6.214, 1.48749),
        (-47.64016, 0.15, None),
        (57.15633, 8.0772, 1.48749),
        (-31.01415, 0.15, None),  # 20
        (-70.69805, 4.3, 1.52996),
        (-41.24778, d22, None),
        (70.17739, 4.002, 1.497),
        (-514.06963, 1.45, None),
        (0.0, 47.0, 1.84666),  # 25
        (0.0, 3.4, 1.51633),
        (0.0, 8.2055, None),  # 27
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
print(json.dumps(out))
