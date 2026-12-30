"""Zoom lens, 8 elements, 5.97 to 16.86 mm, f/2.6 to 4.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (19.901, 3.7, 4.517, 1.000399),
    2: (8.018, 8.581, 4.685, 1.000399),
    3: (1.5, 18.198, 3.494, 1.00019),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000374529, -7.07111e-06, 3.3108e-07, -2.12578e-08, 4.72698e-10, -1.41429e-12, -1.23287e-13, 1.26129e-15),
    8: (0.0, -9.27221e-05, -2.00691e-07, -5.99813e-08, 1.95311e-09, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.000117533, 1.28941e-05, -1.26885e-06, 6.09645e-08, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -1.91397e-05, 3.80313e-06, -1.67517e-07, 3.09028e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (59.839, 1.2, 1.7725),  # 1
        (9.437, 1.51, None),
        (16.832, 1.2, 1.8061),
        (7.14, 2.99, None),
        (15.218, 2.65, 1.74077),  # 5
        (-7565.401, d6, None),
        (0.0, 1.0, None),
        (9.387, 1.88, 1.7725),
        (86.781, 1.75, None),
        (19.477, 2.9, 1.80518),  # 10
        (5.0, 2.76, 1.5168),
        (11.679, 0.31, None),
        (32.514, 1.46, 1.62299),
        (-28.433, d14, None),
        (16.631, 1.84, 1.58913),  # 15
        (73.885, d16, None),
        (0.0, 1.43, 1.5168),
        (0.0, d18, None),  # 18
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
