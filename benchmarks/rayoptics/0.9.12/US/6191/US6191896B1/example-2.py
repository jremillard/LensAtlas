"""Zoom lens, 8 elements, 4.4 to 11.01 mm, f/2.8 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15, d17
    1: (6.98, 0.7, 2.75, 0.8, 2.888193),
    2: (2.64, 1.62, 1.83, 3.47, 2.874235),
    3: (0.8, 2.7, 0.75, 6.07, 2.843133),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000741955, 3.25222e-05, 9.26293e-07, 5.54121e-08),
    15: (0.0, 0.00252516, 0.000190859, -4.95038e-05, 5.47322e-06),
}  # fmt: skip


def rows(d6, d11, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (20.343, 1.0, 1.659275),  # 1
        (4.693, 1.35, None),
        (7.82, 1.0, 1.697),
        (4.386, 1.02, None),
        (8.193, 1.35, 1.847),  # 5
        (9.56, d6, None),
        (17.115, 1.5, 1.494952),
        (-8.881, 0.2, None),
        (4.859, 1.51, 1.487),
        (70.517, 0.7, None),  # 10
        (0.0, d11, None),
        (-13.721, 1.0, 1.847),
        (21.968, d13, None),
        (7.132, 1.26, 1.578153),
        (168.746, d15, None),  # 15
        (0.0, 3.0, 1.51633),
        (0.0, d17, None),  # 17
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
