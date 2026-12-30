"""Zoom lens, 11 elements, 1 to 9.67 mm, f/1.66 to 2.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d16, d19, d21
    1: (0.14, 2.52, 1.18, 0.61, 0.6470684),
    2: (1.91, 0.74, 0.5, 1.29, 0.651534),
    3: (2.25, 0.41, 1.34, 0.45, 0.657331),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-4.50456, -0.309884, 0.250989, 0.64844, -2.27707, 0.0682481),
    13: (-1.91329, 0.0385319, 0.0047181, -0.0025526, 0.000778379, 0.0),
    14: (-6.13608, 0.00923044, 0.0223193, -0.0169313, 0.00473874, 0.0),
    17: (-10.6759, 0.0650657, -0.048477, -0.023297, 0.111685, -0.0925738),
}  # fmt: skip


def rows(d5, d11, d16, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (6.523, 0.19, 1.84666),  # 1
        (3.344, 1.03, 1.696797),
        (-114.984, 0.05, None),
        (3.076, 0.66, 1.696797),
        (8.402, d5, None),  # 5
        (7.328, 0.14, 1.882997),
        (1.0, 0.46, None),
        (-1.173, 0.22, 1.58913),
        (1.622, 0.06, None),
        (1.92, 0.39, 1.84666),  # 10
        (57.279, d11, None),
        (0.0, 0.22, None),
        (1.363, 0.89, 1.58313),
        (-4.724, 0.04, None),
        (2.1, 0.15, 1.84666),  # 15
        (1.242, d16, None),
        (2.591, 0.64, 1.58313),
        (-1.944, 0.14, 1.84666),
        (-3.658, d19, None),
        (0.0, 0.82, 1.51633),  # 20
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
