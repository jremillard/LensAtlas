"""Zoom lens, 8 elements, 4.4 to 11 mm, f/2.8 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.22  # no value depends on it

POSITIONS = {  # d2, d6, d11, d13, d15, d17
    1: (1.1, 7.65, 0.7, 2.8, 0.8, 3.084367),
    2: (3.32, 2.39, 1.75, 1.75, 3.84, 3.033874),
    3: (2.36, 0.8, 2.7, 0.8, 6.38, 2.962565),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.00064909, 7.1748e-05, -4.90624e-06, 4.28163e-07),
    15: (0.0, 0.00248016, 0.00026701, -5.54809e-05, 4.7009e-06),
}  # fmt: skip


def rows(d2, d6, d11, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (24.015, 1.0, 1.544274),  # 1
        (7.697, d2, None),
        (12.686, 1.0, 1.697),
        (3.883, 1.32, None),
        (8.543, 1.36, 1.847),  # 5
        (10.008, d6, None),
        (14.544, 1.45, 1.487),
        (-9.023, 0.2, None),
        (4.913, 1.45, 1.487),
        (35.093, 0.7, None),  # 10
        (0.0, d11, None),
        (-13.815, 1.0, 1.806672),
        (15.169, d13, None),
        (6.537, 1.42, 1.487),
        (-23.648, d15, None),  # 15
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
