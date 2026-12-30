"""Zoom lens, 17 elements, 10.7 to 52 mm, f/2.47 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.53  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d33
    1: (1.3, 31.71, 2.41, 23.75, 5.406197),
    2: (26.39, 13.2, 13.01, 13.15, 8.53675),
    3: (44.92, 3.63, 24.0, 2.16, 10.875347),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (165.286, -1.15849e-05, 7.1162e-09, -6.4158e-11, 3.01107e-13),
}  # fmt: skip


def rows(d5, d13, d19, d22, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (86.597, 2.2, 2.0033),  # 1
        (60.933, 8.0, 1.48749),
        (575.874, 0.2, None),
        (57.564, 5.0, 1.696797),
        (152.745, d5, None),  # 5
        (69.553, 1.5, 1.743997),
        (12.681, 7.7, None),
        (-87.086, 1.2, 1.712995),
        (31.485, 0.2, None),
        (19.959, 4.8, 1.805181),  # 10
        (205.19, 0.7, None),
        (-189.317, 1.05, 1.60342),
        (46.681, d13, None),
        (0.0, 1.4, None),
        (-25.412, 0.7, 1.800999),  # 15
        (21.168, 3.8, 1.693501),
        (-21.644, 0.12, None),
        (40.587, 3.2, 1.719995),
        (-49.292, d19, None),
        (-31.01, 2.05, 1.84666),  # 20
        (-16.841, 0.75, 1.638539),
        (-4955.327, d22, None),
        (-200.777, 3.0, 1.583126),
        (-43.989, 1.4, None),
        (-29.407, 1.1, 1.84666),  # 25
        (-880.863, 5.4, 1.51633),
        (-25.603, 0.2, None),
        (92.993, 5.6, 1.43875),
        (-36.192, 0.2, None),
        (98.165, 3.8, 1.43875),  # 30
        (-88.335, 2.0, None),
        (0.0, 30.0, 1.51633),
        (0.0, d33, None),  # 33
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
