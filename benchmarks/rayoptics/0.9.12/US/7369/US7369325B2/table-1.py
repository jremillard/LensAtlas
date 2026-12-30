"""Zoom lens, 11 elements, 6.78 to 64 mm, f/2.8 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d11, d19, d21, d25
    1: (1.3689, 20.74526, 6.56962, 3.1, 1.073506),
    2: (25.19752, 5.2868, 10.33615, 6.59899, 1.073622),
    3: (29.72851, 0.82362, 21.76115, 2.39239, 1.073743),
}

ASPHERES = {  # surface: K, A6, A8
    7: (-0.1663, 9.2905e-07, -4.8374e-08),
    13: (-1.919, -3.9289e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (149.3765, 1.2, 2.00069),  # 1
        (51.9182, 3.6, 1.49782),
        (-76.568, 0.1, None),
        (35.0375, 2.5, 1.795),
        (109.5761, d5, None),  # 5
        (-176.8587, 1.0, 1.76684),
        (6.7898, 2.5, None),
        (-21.5979, 1.0, 1.816),
        (55.7776, 0.3, None),
        (16.1058, 2.0, 1.808095),  # 10
        (-92.6325, d11, None),
        (0.0, 0.5, None),
        (12.3441, 2.1, 1.58313),
        (-27.6923, 0.1, None),
        (5.7682, 2.8, 1.49782),  # 15
        (33.7455, 1.0, 1.85026),
        (4.9538, 1.1, None),
        (111.7796, 1.7, 1.49782),
        (-19.4238, d19, None),
        (11.9959, 1.7, 1.49782),  # 20
        (37.1807, d21, None),
        (0.0, 1.65, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),
        (0.0, d25, None),  # 25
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
