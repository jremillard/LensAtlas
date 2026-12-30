"""Zoom lens, 13 elements, 1 to 19.5 mm, f/1.65 to 3.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d18, d21, d26
    1: (0.14, 6.31, 0.89, 2.01, 0.309464),
    2: (5.5, 0.91, 2.28, 0.65, 0.300688),
    3: (6.52, 0.24, 0.28, 2.31, 0.301304),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (1.48517, -0.00764901, -0.00146274, 0.000513877, 0.000105015, -6.03397e-05),
    24: (-5.32458, -0.0570017, 0.0957074, -0.0173295, -0.141032, 0.100773),
}  # fmt: skip


def rows(d6, d12, d18, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (9.966, 0.29, 1.84666),  # 1
        (6.564, 0.12, None),
        (7.63, 0.82, 1.43387),
        (-46.775, 0.05, None),
        (5.371, 0.88, 1.603112),  # 5
        (23.654, d6, None),
        (28.447, 0.15, 1.882997),
        (1.488, 0.52, None),
        (-2.068, 0.15, 1.804),
        (8.091, 0.21, None),  # 10
        (6.512, 0.44, 1.84666),
        (-4.557, d12, None),
        (0.0, 0.32, None),
        (5.317, 0.77, 1.696797),
        (-6.321, 0.05, None),  # 15
        (22.247, 0.17, 1.846659),
        (2.59, 1.07, 1.696797),
        (-4.573, d18, None),
        (-4.188, 0.15, 1.603112),
        (1.42, 0.49, 1.84666),  # 20
        (2.789, d21, None),
        (2.47, 0.15, 1.84666),
        (1.173, 1.2, 1.583126),
        (-2.036, 0.24, None),
        (0.0, 0.9, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
