"""Zoom lens, 10 elements, 2.66 to 91.98 mm, f/2.06 to 5.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.13  # no value depends on it

POSITIONS = {  # d5, d11, d16, d19, d21
    1: (0.65, 23.14, 7.68, 5.97, 1.26458),
    2: (15.94, 7.85, 3.62, 10.04, 1.262368),
    3: (22.49, 1.3, 11.45, 2.21, 1.263142),
}

ASPHERES = {  # surface: K, A5, A6, A7, A8, A9
    13: (-1.18213, 2.41938e-06, 0.0, -4.67393e-07, 0.0, 1.84465e-08),
    14: (-13.3778, -1.79477e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d16, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (37.258, 1.05, 1.805181),  # 1
        (18.48, 4.21, 1.696797),
        (-651.893, 0.25, None),
        (18.345, 1.8, 1.696797),
        (29.55, d5, None),  # 5
        (27.5, 0.6, 1.834807),
        (4.076, 1.72, None),
        (-45.434, 0.6, 1.804),
        (7.66, 0.75, None),
        (7.275, 1.29, 1.92286),  # 10
        (17.489, d11, None),
        (0.0, 1.1, None),
        (9.929, 2.75, 1.583126),
        (-21.867, 0.65, None),
        (12.114, 0.6, 1.84666),  # 15
        (7.614, d16, None),
        (13.393, 2.9, 1.518229),
        (-5.225, 0.6, 1.84666),
        (-8.241, d19, None),
        (0.0, 2.13, 1.51633),  # 20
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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
