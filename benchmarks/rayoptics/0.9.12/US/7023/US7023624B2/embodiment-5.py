"""Zoom lens, 12 elements, 1 to 9.57 mm, f/1.85 to 2.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d19, d24
    1: (0.14, 3.29, 0.89, 0.6340035),
    2: (2.57, 0.86, 0.42, 1.112104),
    3: (3.26, 0.18, 1.23, 0.2876212),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    11: (-1.23771, 0.00141333, 0.01867, -0.0259136, 0.0509119, 0.00693038, -0.0558759, 0.0, 0.0256279),
    16: (0.540518, 0.0, -0.00877131, 0.0, 0.00751739, 0.0, -0.00919106, 0.0, 0.00379417),
}  # fmt: skip


def rows(d5, d10, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (10.61, 0.24, 1.84666),  # 1
        (4.621, 1.16, 1.603112),
        (-30.097, 0.04, None),
        (4.011, 0.71, 1.772499),
        (11.86, d5, None),  # 5
        (11.701, 0.14, 1.882997),
        (1.172, 0.61, None),
        (-2.18, 0.14, 1.518229),
        (1.644, 0.44, 1.84666),
        (12.783, d10, None),  # 10
        (1.548, 0.48, 1.583126),
        (8.572, 0.24, None),
        (0.0, 0.05, None),
        (2.237, 0.14, 1.84666),
        (1.409, 0.72, None),  # 15
        (3.602, 0.53, 1.583126),
        (-4.741, 0.14, 1.805181),
        (-8.206, 0.24, None),
        (0.0, d19, None),
        (2.627, 0.76, 1.696797),  # 20
        (-1.906, 0.12, 1.84666),
        (-6.931, 0.48, None),
        (0.0, 0.54, 1.51633),
        (0.0, d24, None),  # 24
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
