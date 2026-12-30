"""Zoom lens, 11 elements, 4.167 to 56.25 mm, f/1.45 to 1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d14, d17, d19
    1: (0.6, 25.935, 8.3053, 2.0108, 1.774322),
    2: (19.415, 7.12, 4.6678, 5.6483, 1.777528),
    3: (23.42, 3.115, 6.6035, 3.7126, 1.776258),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -2.27425e-06, 2.61039e-07, -1.12618e-07, 8.34883e-10),
    11: (0.0, -0.000131558, -8.26093e-07, 3.09874e-08, -1.31465e-11),
    12: (0.0, 0.000257561, -1.25429e-06, 9.21017e-08, -1.15056e-09),
    15: (0.0, -0.00019324, -1.33396e-06, 9.29033e-08, -3.91206e-09),
}  # fmt: skip


def rows(d5, d10, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (57.356, 1.5, 1.84666),  # 1
        (29.666, 9.0, 1.60311),
        (-325.613, 0.25, None),
        (27.006, 5.25, 1.6779),
        (84.223, d5, None),  # 5
        (84.223, 1.0, 1.7725),
        (7.324, 4.25, None),
        (-11.842, 1.0, 1.66547),
        (8.418, 3.5, 1.80518),
        (358.315, d10, None),  # 10
        (9.38, 4.63, 1.60602),
        (-12.936, 0.88, None),
        (-27.143, 0.88, 1.80518),
        (23.067, d14, None),
        (17.011, 4.0, 1.60602),  # 15
        (-7.236, 0.88, 1.80518),
        (-12.235, d17, None),
        (0.0, 4.0, 1.51633),
        (0.0, d19, None),  # 19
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
