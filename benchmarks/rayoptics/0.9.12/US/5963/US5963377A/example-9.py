"""Zoom lens, 13 elements, 5.1 to 14.5 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d12, d16, d22, d26
    1: (13.505, 0.143, 0.809, 0.5, 0.4987428),
    2: (4.28, 0.665, 0.706, 1.886, 0.4987162),
    3: (0.1, 1.43, 0.1, 3.716, 0.4986963),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -0.00011744, -1.1084e-05, 1.3491e-07, -1.2471e-09, -3.6737e-10),
    26: (0.0, 0.013532, -0.0011449, 4.9295e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d16, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (20.037, 0.15, 1.7725),  # 1
        (5.811, 1.774, None),
        (7.548, 0.15, 1.7725),
        (6.187, 0.1, None),
        (6.246, 0.862, 1.84666),  # 5
        (9.239, d6, None),
        (7.048, 0.15, 1.834),
        (3.275, 1.276, 1.6968),
        (-8.844, 0.15, 1.75),
        (-31.87, 0.1, None),  # 10
        (3.561, 1.854, 1.618),
        (3.522, d12, None),
        (0.0, 0.202, None),
        (-7.505, 0.315, 1.80518),
        (-2.963, 0.15, 1.7495),  # 15
        (6.113, d16, None),
        (6.466, 0.703, 1.671),
        (-4.099, 0.1, None),
        (6.63, 0.478, 1.67),
        (-321.288, 0.379, None),  # 20
        (-3.609, 0.15, 1.7552),
        (23.645, d22, None),
        (0.0, 4.0, 1.5168),
        (0.0, 0.5, None),
        (0.0, 2.0, 1.5168),  # 25
        (-4.0, d26, None),  # 26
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
