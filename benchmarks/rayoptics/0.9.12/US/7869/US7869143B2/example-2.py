"""Camera lens, 8 elements, 5.98 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # object distance, d7, d13, d15
    1: (1e10, 3.96, 3.42, 5.52),
    2: (300.0, 3.8, 3.58, 5.52),
    3: (125.0, 3.6, 3.71, 5.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.82391, 3.31963e-05, -2.95366e-06, -1.27633e-07, -1.85327e-09),
    6: (0.0, 2.42187e-05, -1.63597e-06, 1.14965e-07, -2.86332e-09),
    14: (-26.92849, 0.000483215, -2.95824e-05, 7.23757e-07, -1.04774e-08),
}  # fmt: skip


def rows(d7, d13, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (30.355, 1.2, 1.43875),  # 1
        (6.7, 2.29, None),
        (13.832, 1.2, 1.51633),
        (5.0, 9.48, None),
        (18.805, 1.79, 1.6935),  # 5
        (-27.648, 4.99, None),
        (0.0, d7, None),
        (26.537, 2.19, 1.43875),
        (-9.0, 1.0, 1.71736),
        (-20.855, 0.2, None),  # 10
        (23.697, 1.0, 1.71736),
        (10.43, 2.39, 1.603),
        (-28.971, d13, None),
        (15.605, 1.21, 1.51633),
        (33.725, d15, None),  # 15
        (0.0, 1.24, 1.5),
        (0.0, 0.898758, None),  # 17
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
print(json.dumps(out))
