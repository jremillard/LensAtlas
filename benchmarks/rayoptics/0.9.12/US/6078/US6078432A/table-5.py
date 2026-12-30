"""Zoom lens, 9 elements, 23.31 to 87.13 mm, f/5.7 to 9.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d7, d15, d19
    1: (3.0, 0.6, 6.79, 4.548954),
    2: (5.11, 5.79, 1.6, 44.98444),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.0057223, -0.0001014581, -5.429798e-07, -7.740082e-09, -5.647785e-11),
    15: (-0.5370596, 8.848573e-05, 3.86585e-07, 9.685035e-09, 8.249286e-11),
    16: (-1.4767531, 4.340429e-05, 7.198304e-07, 7.560969e-10, -8.295763e-11),
    17: (0.3994311, 1.125468e-06, -1.619141e-07, -1.839899e-10, 1.957988e-11),
}  # fmt: skip


def rows(d6, d7, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (32.671, 1.79, 1.5804),  # 1
        (140.573, 2.01, None),
        (-28.011, 2.5, 1.834),
        (156.857, 0.1, None),
        (11.877, 1.61, 1.48749),  # 5
        (61.968, d6, None),
        (0.0, d7, None),
        (-17.0, 1.0, 1.77706),
        (-31.981, 0.1, None),
        (12.16, 2.22, 1.48749),  # 10
        (-104.818, 2.15, None),
        (81.123, 1.0, 1.834),
        (30.593, 0.1, None),
        (31.79, 1.96, 1.68873),
        (-17.93, d15, None),  # 15
        (-7.407, 1.4, 1.49023),
        (-10.9, 0.1, None),
        (-10.012, 1.3, 1.69835),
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
print(json.dumps(out))
