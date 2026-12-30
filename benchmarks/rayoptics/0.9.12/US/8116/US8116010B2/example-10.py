"""Projection lens with variable focal length, 7 elements, 1 to 1.16 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d15, d17
    1: (0.885, 0.142, 0.651, -0.009922739),
    2: (0.717, 0.236, 0.684, -0.01273364),
    3: (0.578, 0.338, 0.707, -0.01434744),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-16.92814, -0.0995702, 1.31006, -1.30524, 0.222254, 0.04535, 0.620484, -0.22146, 0.245061, -1.41401, 0.644479, 2.84112, -6.78317, 6.94351, -2.64884),
    2: (2.30292, -0.0641762, 1.07416, 0.280957, -3.18233, 2.66761, 1.41093, -0.734683, -1.5974, 1.9692, -7.33039, 5.77029, -5.0779, 20.3886, -15.8439),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-3.065, 0.209, 1.491),  # 1
        (-6.827, 0.328, None),
        (-3.639, 0.065, 1.4875),
        (0.979, d4, None),
        (2.404, 0.186, 1.804),  # 5
        (-4.875, 0.365, None),
        (0.0, 1.1, None),
        (12.949, 0.14, 1.7292),
        (-1.661, d9, None),
        (-1.125, 0.104, 1.8052),  # 10
        (2.861, 0.059, None),
        (-9.353, 0.365, 1.713),
        (-1.41, 0.189, None),
        (2.22, 0.303, 1.713),
        (-3.186, d15, None),  # 15
        (0.0, 1.268, 1.5163),
        (0.0, d17, None),  # 17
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
