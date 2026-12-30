"""Zoom lens, 17 elements, 17.55 to 82.48 mm, f/4 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.88  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d25, d30
    1: (2.15, 14.25, 4.28, 0.8, 8.51, 38.068519),
    2: (14.6, 8.92, 1.72, 5.17, 4.14, 45.246652),
    3: (29.74, 2.92, 1.74, 8.72, 0.59, 50.837623),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    26: (2.051, -1.185e-05, 5.933e-08, -8.805e-10, 4.935e-12, -1.351e-14),
    27: (-0.1619, 1.316e-05, 8.793e-08, -7.941e-10, 3.942e-12, -9.874e-15),
}  # fmt: skip


def rows(d5, d13, d14, d20, d25, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (103.77, 1.4, 1.8467),  # 1
        (47.288, 7.75, 1.6031),
        (0.0, 0.12, None),
        (42.152, 5.6, 1.734),
        (133.136, d5, None),  # 5
        (154.643, 1.2, 1.7725),
        (10.222, 5.02, None),
        (-92.741, 1.0, 1.883),
        (26.583, 0.15, None),
        (16.82, 5.5, 1.8052),  # 10
        (-42.034, 0.05, None),
        (-39.123, 1.0, 1.804),
        (52.275, d13, None),
        (0.0, d14, None),
        (47.384, 0.8, 1.72),  # 15
        (13.423, 2.85, 1.4875),
        (-69.538, 0.15, None),
        (22.286, 4.3, 1.4875),
        (-11.903, 0.9, 1.6889),
        (-18.297, d20, None),  # 20
        (-64.282, 2.0, 1.8467),
        (-17.706, 0.8, 1.762),
        (79.572, 8.7, None),
        (-17.203, 1.2, 1.6031),
        (-31.365, d25, None),  # 25
        (45.229, 8.25, 1.5691),
        (-18.758, 2.01, None),
        (-29.881, 3.5, 1.5174),
        (-17.406, 2.1, 1.7847),
        (-39.632, d30, None),  # 30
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
