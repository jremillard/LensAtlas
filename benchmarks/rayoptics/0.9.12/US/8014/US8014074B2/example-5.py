"""Viewfinder, 5 elements, 52.43 to 50.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9
    1: (2.44, 2.28),
    2: (0.7, 4.0),
    3: (4.04, 0.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (6.22533, 8.19944e-07, -2.20569e-07, 1.71777e-10, 2.06967e-12),
    8: (0.912674, -1.62878e-05, -2.56717e-07, -2.36385e-10, 3.61096e-12),
    10: (1.3849, -1.32981e-05, 2.0145e-08, 1.54281e-09, -8.54007e-12),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6, None),  # 1
        (0.0, 1.0, 1.58306),
        (0.0, 3.3, None),
        (0.0, 84.53, 1.51633),
        (0.0, 0.9, None),  # 5
        (-155.465, 1.75, 1.58306),
        (53.653, d7, None),
        (27.744, 4.94, 1.5247),
        (-38.038, d9, None),
        (24.368, 5.7, 1.5247),  # 10
        (-60.857, 1.64, None),
        (-97.437, 1.82, 1.58306),
        (60.0, 1.73, None),
        (0.0, 2.5, 1.49171),
        (16.782, 22.0, None),  # 15
        (0.0, 0.0, None),  # 16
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
