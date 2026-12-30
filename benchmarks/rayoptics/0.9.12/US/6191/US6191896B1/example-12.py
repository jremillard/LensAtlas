"""Zoom lens, 6 elements, 6.05 to 17.89 mm, f/2.85 to 4.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (13.77, 1.86, 5.44, 1.000594),
    2: (4.34, 1.13, 10.59, 1.007853),
    3: (0.8, 0.8, 16.47, 1.01053),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00016303, 2.55415e-06, -5.31262e-08, 7.90668e-10),
    11: (0.0, 0.00138834, -7.79295e-05, 3.03118e-05, -2.9898e-06),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-72.419, 1.3, 1.72874),  # 1
        (5.808, 0.93, None),
        (7.198, 1.8, 1.84803),
        (13.0, d4, None),
        (6.267, 2.2, 1.685748),  # 5
        (-43.246, 0.8, None),
        (0.0, 1.2, None),
        (-7.776, 1.5, 1.846659),
        (65.507, d9, None),
        (8.656, 2.0, 1.583126),  # 10
        (-23.048, d11, None),
        (25.7, 1.5, 1.847),
        (0.0, 0.2, None),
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
