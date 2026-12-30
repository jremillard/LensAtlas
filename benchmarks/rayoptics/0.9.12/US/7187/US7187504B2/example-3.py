"""Zoom lens, 14 elements, 1 to 19.5 mm, f/1.65 to 3.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d13, d19, d22, d27
    1: (0.14, 5.97, 0.75, 2.52, 0.292605),
    2: (5.23, 0.81, 2.6, 0.73, 0.292946),
    3: (6.2, 0.26, 0.26, 2.66, 0.292373),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (0.578318, -0.00811169, -0.000161157, 1.86577e-05, 9.49501e-05, -3.05828e-05),
    25: (-4.81606, -0.0411528, 0.101847, -0.051864, -0.117372, 0.100029),
}  # fmt: skip


def rows(d6, d13, d19, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (9.932, 0.29, 1.84666),  # 1
        (6.622, 0.15, None),
        (7.398, 0.9, 1.43387),
        (-27.686, 0.05, None),
        (5.289, 0.72, 1.603112),  # 5
        (19.119, d6, None),
        (48.055, 0.15, 2.0033),
        (1.43, 0.46, None),
        (-2.922, 0.15, 1.772499),
        (-29.708, 0.05, None),  # 10
        (3.28, 0.76, 1.84666),
        (-2.028, 0.12, 1.834807),
        (16.076, d13, None),
        (0.0, 0.32, None),
        (5.17, 0.79, 1.696797),  # 15
        (-5.998, 0.05, None),
        (25.369, 0.17, 1.846659),
        (2.546, 1.1, 1.696797),
        (-4.534, d19, None),
        (-4.579, 0.15, 1.603112),  # 20
        (1.525, 0.49, 1.84666),
        (2.939, d22, None),
        (2.32, 0.15, 1.84666),
        (1.184, 1.23, 1.583126),
        (-2.18, 0.24, None),  # 25
        (0.0, 0.9, 1.51633),
        (0.0, d27, None),  # 27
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
