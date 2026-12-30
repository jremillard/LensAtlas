"""Zoom lens, 13 elements, 1 to 15.79 mm, f/1.85 to 3.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d19, d22, d24
    1: (0.12, 4.36, 1.57, 0.59, 1.135438),
    2: (3.65, 0.84, 0.39, 1.77, 1.129508),
    3: (4.32, 0.16, 1.95, 0.21, 1.125978),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (-1.57942, 0.00538617, 0.000916238, 0.000266834, -0.00130429, 0.000604124),
    20: (-4.09278, 0.0165647, -0.00909464, 0.00617476, 0.014163, -0.0218714),
}  # fmt: skip


def rows(d5, d13, d19, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (10.171, 0.28, 1.84666),  # 1
        (4.985, 1.0, 1.603112),
        (-82.248, 0.05, None),
        (4.772, 0.69, 1.772499),
        (13.859, d5, None),  # 5
        (9.431, 0.14, 1.834807),
        (1.159, 0.69, None),
        (-3.129, 0.14, 1.804),
        (7.28, 0.1, None),
        (2.761, 0.47, 1.84666),  # 10
        (-4.744, 0.0, 1.84666),
        (-4.744, 0.13, 1.834807),
        (8.175, d13, None),
        (2.435, 0.46, 1.73077),
        (13.215, 0.39, None),  # 15
        (0.0, 0.51, None),
        (6.152, 0.13, 1.84666),
        (1.731, 0.75, 1.51633),
        (-9.116, d19, None),
        (2.939, 0.4, 1.6935),  # 20
        (-6.942, 0.13, 1.84666),
        (-34.816, d22, None),
        (0.0, 0.76, 1.51633),
        (0.0, d24, None),  # 24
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
