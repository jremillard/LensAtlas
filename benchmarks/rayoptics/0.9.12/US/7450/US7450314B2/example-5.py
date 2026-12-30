"""Zoom lens, 9 elements, 6.61 to 31.75 mm, f/2.8 to 3.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d7, d11, d14, d16
    1: (0.57, 10.77, 0.38, 3.32, 4.05),
    2: (6.16, 6.27, 2.63, 6.97, 3.22),
    3: (11.61, 0.43, 0.28, 11.0, 2.76),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.81359e-05, -1.31494e-07, 0.0, 0.0),
    2: (0.0, 1.01441e-05, -3.0888e-09, 0.0, 0.0),
    3: (0.0, 0.000278275, -3.87019e-06, 1.47604e-07, -2.32474e-09),
    4: (-0.584, 0.000250636, 2.47399e-06, 2.47163e-07, 4.96916e-09),
    9: (-0.811, 0.000556562, 1.18629e-05, -2.52008e-07, -2.82755e-08),
    11: (0.0, 0.00125468, 3.36566e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d7, d11, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (14.666, 3.2, 1.43875),  # 1
        (-54.521, d2, None),
        (-38.229, 0.8, 1.8061),
        (9.63, 2.19, None),
        (-8.74, 0.7, 1.58913),  # 5
        (32.581, 1.48, 1.92286),
        (-27.615, d7, None),
        (0.0, 0.37, None),
        (7.8, 2.57, 1.77377),
        (-6.8, 0.61, 1.68893),  # 10
        (19.246, d11, None),
        (5.37, 2.06, 1.883),
        (-129.784, 0.51, 2.00069),
        (4.191, d14, None),
        (20.499, 2.35, 1.80518),  # 15
        (-17.739, d16, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 20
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
