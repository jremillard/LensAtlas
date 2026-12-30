"""Projection zoom lens, 11 elements, 1 to 1.66 mm, f/1.7 to 2.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19, d23
    1: (1.314, 1.508, 0.223, 0.026, 0.001545069),
    2: (0.718, 0.924, 0.873, 0.551, 0.001414574),
    3: (0.524, 0.458, 1.207, 0.875, 0.001346973),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (-10.9973, 0.29467, -0.03907, -0.35461, 0.35538, -0.1114, 0.029809, -0.059436, 0.032601, 0.01292, -0.016142, 0.004102),
    2: (0.0, 0.37994, -0.48095, 0.71945, -0.84803, 0.26702, 0.43195, -0.35526, 0.046397, -0.09913, 0.15784, -0.056164),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-4.096, 0.212, 1.491),  # 1
        (0.0, 0.627, None),
        (-3.58, 0.087, 1.6385),
        (1.861, d4, None),
        (52.157, 0.197, 1.834),  # 5
        (-3.864, 0.017, None),
        (1.956, 0.188, 1.834),
        (3.666, d8, None),
        (2.382, 0.19, 1.4875),
        (-8.798, d10, None),  # 10
        (-2.609, 0.057, 1.8467),
        (2.419, 0.074, None),
        (-20.334, 0.158, 1.7725),
        (-1.718, 0.079, None),
        (-0.961, 0.069, 1.8052),  # 15
        (3.265, 0.378, 1.6031),
        (-1.433, 0.033, None),
        (16.016, 0.312, 1.8052),
        (-2.01, d19, None),
        (3.146, 0.257, 1.6031),  # 20
        (-7.852, 0.701, None),
        (0.0, 1.504, 1.5163),
        (0.0, d23, None),  # 23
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
