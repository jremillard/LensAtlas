"""Zoom lens, 11 elements, 1 to 11.74 mm, f/1.65 to 2.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d21
    1: (0.12, 3.0, 1.87, 1.19, 0.1682856),
    2: (2.35, 0.77, 1.12, 1.94, 0.1661887),
    3: (2.78, 0.34, 2.3, 0.77, 0.1399264),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-1.57869, -0.0377645, -0.54659, 3.47725, -9.37223, 8.7093),
    14: (-0.584644, 0.0268981, -0.00359923, 0.00263347, -0.00073364, 0.0),
    19: (-56.2967, -0.0823978, 0.0517042, 0.0306629, -0.0768289, 0.040046),
}  # fmt: skip


def rows(d5, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (7.872, 0.24, 1.84666),  # 1
        (4.028, 1.24, 1.696797),
        (-35.697, 0.04, None),
        (3.098, 0.66, 1.603112),
        (7.132, d5, None),  # 5
        (8.217, 0.12, 1.882997),
        (1.051, 0.56, None),
        (-1.339, 0.28, 1.66532),
        (2.521, 0.32, 1.84666),
        (-7.693, d10, None),  # 10
        (0.0, 0.19, None),
        (2.526, 0.12, 1.84666),
        (2.151, 0.78, 1.58313),
        (-3.551, 0.04, None),
        (3.414, 0.13, 1.84666),  # 15
        (2.834, d16, None),
        (2.834, 0.12, 1.84666),
        (1.464, 0.71, 1.58313),
        (-4.123, d19, None),
        (0.0, 0.71, 1.51633),  # 20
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
