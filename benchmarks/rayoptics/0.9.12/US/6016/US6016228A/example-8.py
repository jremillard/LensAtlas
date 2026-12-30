"""Zoom lens, 7 elements, 9 to 27 mm, f/2.8 to 3.983. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.45  # no value depends on it

POSITIONS = {  # d2, d8, d9, d13, d15, d21
    1: (1.0, 21.89, 15.023, 4.179, 2.0, 1.289802),
    2: (10.882, 12.007, 7.392, 9.875, 3.936, 1.28958),
    3: (19.89, 3.0, 1.5, 12.5, 7.202, 1.289604),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -5.7408e-05, 8.5612e-08, -1.6458e-09, 1.4584e-11),
}  # fmt: skip


def rows(d2, d8, d9, d13, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (40.4069, 5.7, 1.51633),  # 1
        (0.0, d2, None),
        (79.0345, 1.3923, 1.51633),
        (14.8002, 4.6342, None),
        (-1666.9155, 1.365, 1.51633),  # 5
        (13.5757, 5.9493, None),
        (15.749, 2.5019, 1.84666),
        (20.2359, d8, None),
        (0.0, d9, None),
        (29.5959, 5.0728, 1.72916),  # 10
        (-18.7064, 0.1647, None),
        (-16.5207, 0.8, 1.84666),
        (-72.5622, d13, None),
        (104.1454, 3.3133, 1.56384),
        (-17.9843, d15, None),  # 15
        (0.0, 21.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 1.0, 1.51),
        (0.0, 1.0, None),
        (0.0, 0.8, 1.523),  # 20
        (0.0, d21, None),  # 21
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
