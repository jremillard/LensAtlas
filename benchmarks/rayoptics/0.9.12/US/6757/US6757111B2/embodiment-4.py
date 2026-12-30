"""Zoom lens, 7 elements, 5.65 to 16.3 mm, f/2.83 to 5.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (13.4, 4.763, 1.286, 0.9993372),
    2: (4.64, 10.724, 1.086, 0.9991798),
    3: (1.373, 16.285, 1.286, 0.9996015),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.22, 0.00039183, 6.7725e-06, -3.5091e-07, 6.8138e-09),
    6: (-2.03604, -3.3027e-05, -5.5396e-06, -3.5091e-07, 6.8138e-09),
    12: (-1.0, 0.00011533, -8.5084e-06, 3.3444e-07, -4.1e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (111.036, 1.4, 1.80432),  # 1
        (5.459, 2.3, None),
        (10.375, 2.0, 1.84666),
        (29.658, d4, None),
        (0.0, 0.6, None),  # 5
        (9.954, 1.8, 1.60602),
        (-22.683, 0.25, None),
        (6.037, 2.5, 1.7859),
        (-8.461, 0.8, 1.72825),
        (3.364, d10, None),  # 10
        (14.1, 2.5, 1.60602),
        (-20.181, d12, None),
        (0.0, 1.7, 1.5168),
        (0.0, d14, None),  # 14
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
