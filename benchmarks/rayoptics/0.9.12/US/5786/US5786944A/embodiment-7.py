"""Zoom lens, 6 elements, 82 to 158 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d13
    1: (8.254, 13.283, 29.62713),
    2: (15.381, 5.579, 52.152615),
    3: (19.231, 1.0, 74.484333),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (0.0, -4.3351e-05, 2.3167e-07, -1.0817e-08, 1.5377e-10, -8.4872e-13, 7.8185e-18, 1.1566e-19),
    7: (0.0, -3.6494e-07, 1.0444e-08, 4.6241e-12, -1.0907e-13, -2.5801e-16, -1.2835e-16, 0.0),
    10: (0.0, -3.311e-05, 2.943e-07, 4.6163e-09, -7.0917e-11, 8.6252e-13, 1.2445e-16, 2.2007e-18),
    13: (0.0, -6.0404e-05, 7.8833e-07, -1.5752e-08, 2.6799e-10, -1.5938e-12, 0.0, -2.3419e-18),
}  # fmt: skip


def rows(d4, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (24.101, 5.52, 1.713),  # 1
        (-164.342, 0.98, None),
        (-146.567, 1.92, 1.80741),
        (47.397, d4, None),
        (0.0, 0.8, None),  # 5
        (-58.62, 1.0, 1.85),
        (170.198, 5.32, None),
        (1741.917, 3.02, 1.5168),
        (-16.363, d9, None),
        (-52.846, 1.84, 1.7985),  # 10
        (-18.357, 0.45, None),
        (-14.861, 0.75, 1.805),
        (193.602, d13, None),  # 13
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
