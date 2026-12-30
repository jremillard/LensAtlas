"""Zoom lens, 12 elements, 1 to 11.74 mm, f/1.65 to 2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d21
    1: (0.12, 3.11, 1.5, 1.19, 0.3494057),
    2: (2.45, 0.79, 0.65, 2.04, 0.3427883),
    3: (2.89, 0.35, 1.7, 0.99, 0.3420007),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-1.38194, -0.0281718, -0.142572, 0.291703, -0.534313, 0.500674),
    12: (-0.0827105, -0.0356699, -0.000136587, -0.00262035, 4.54823e-05, 0.0),
    17: (-16.7686, 0.0876614, -0.0478988, -0.0291551, 0.067982, -0.0293587),
}  # fmt: skip


def rows(d5, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (7.586, 0.24, 1.84666),  # 1
        (3.892, 1.24, 1.696797),
        (-42.787, 0.04, None),
        (3.272, 0.64, 1.603112),
        (7.569, d5, None),  # 5
        (7.455, 0.12, 1.882997),
        (1.083, 0.53, None),
        (-1.578, 0.28, 1.66532),
        (1.393, 0.4, 1.84666),
        (38.755, d10, None),  # 10
        (0.0, 0.19, None),
        (1.705, 0.92, 1.58313),
        (-4.019, 0.12, 1.84666),
        (-4.815, 0.04, None),
        (2.346, 0.13, 1.84666),  # 15
        (1.529, d16, None),
        (2.684, 0.61, 1.58313),
        (-2.037, 0.12, 1.84666),
        (-4.083, d19, None),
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
