"""Zoom lens, 6 elements, 7.511 to 21.633 mm, f/2.88 to 4.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.38  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (15.42, 4.1, 6.28),
    2: (4.74, 4.19, 11.59),
    3: (1.07, 4.41, 16.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-3.702, 0.0012921, -2.94031e-05, 6.63852e-07, -7.48401e-09),
    6: (-2.011, 0.0012927, -8.81428e-06, 1.57107e-06, -3.88466e-08),
    9: (0.0, 0.00194125, 3.03189e-05, 1.16357e-05, 1.55401e-07),
    10: (0.0, -0.000101517, 5.70765e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-55.947, 0.9, 1.8061),  # 1
        (6.646, 1.62, None),
        (11.161, 1.82, 2.00069),
        (30.512, d4, None),
        (0.0, -0.67, None),  # 5
        (5.808, 3.51, 1.7432),
        (16.319, 0.6, 1.84666),
        (5.2, 1.36, 1.58313),
        (26.43, d9, None),
        (24.745, 1.24, 1.52542),  # 10
        (7929.558, d11, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.46, None),  # 15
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
