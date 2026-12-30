"""Zoom lens, 9 elements, 82 to 234 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20
    1: (6.334, 11.827, 28.745846),
    2: (29.731, 5.615, 39.48751),
    3: (33.915, 1.0, 78.568544),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -6.0523e-05, -3.9512e-07, 5.9832e-09, -4.4617e-11, 4.435e-14),
    15: (0.0, -0.00013498, 7.9659e-07, -9.1736e-09, 8.9663e-11, -5.1932e-13),
    18: (0.0, -0.00014838, 7.0475e-07, -7.681e-09, 5.9949e-11, -3.9824e-13),
}  # fmt: skip


def rows(d5, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (41.589, 6.12, 1.834),  # 1
        (139.887, 1.5, None),
        (32.987, 8.63, 1.48749),
        (144.8, 1.3, 1.84666),
        (31.525, d5, None),  # 5
        (0.0, 1.7, None),
        (-25.236, 0.9, 1.805),
        (84.973, 0.84, None),
        (0.0, 3.24, None),
        (-408.893, 3.2, 1.48749),  # 10
        (-16.423, 0.1, None),
        (68.284, 3.33, 1.48749),
        (-20.411, 0.1, None),
        (0.0, d14, None),
        (-472.567, 0.8, 1.7725),  # 15
        (20.582, 1.72, None),
        (-146.639, 0.8, 1.7545),
        (32.46, 0.1, None),
        (57.832, 2.0, 1.7985),
        (-59.876, d20, None),  # 20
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
