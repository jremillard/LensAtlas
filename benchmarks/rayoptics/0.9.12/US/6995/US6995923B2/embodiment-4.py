"""Compact zoom lens, 4 elements, f = 100 to 200 mm, f/2.8 to 4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9
    1: (92.0, 36.61, 19.71),
    2: (16.76, 33.62, 97.94),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 2.2263e-05, -4.6691e-08, -1.3474e-10, -1.7243e-12, 1.2629e-15, 3.7765e-18, 3.5878e-21, 1.3131e-23),
    2: (0.0, 9.5603e-06, 4.5913e-07, 9.4316e-10, -4.9806e-13, 9.3479e-16, 2.3479e-18, 7.2134e-22, 3.253e-24),
    6: (0.0, 1.6738e-06, -3.8285e-07, 3.0831e-12, -6.2675e-13, 3.9022e-21, 7.3554e-18, 2.9448e-26, 3.4362e-26),
    7: (0.0, -6.7567e-07, 7.3144e-08, -9.2387e-13, 1.1436e-12, -4.511e-20, 2.6337e-19, -3.2543e-27, 7.8871e-25),
    8: (0.0, 3.4393e-06, -1.4111e-06, 2.0023e-11, 4.0419e-13, -1.2653e-15, 5.6849e-19, 2.7296e-22, -2.965e-26),
    9: (0.0, -8.0165e-06, -1.3068e-06, -9.121e-10, 1.334e-13, 2.1436e-16, 9.5775e-19, -1.0526e-22, 5.6785e-26),
}  # fmt: skip


def rows(d4, d7, d9):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-778.11, 29.36, 1.51),  # 1
        (109.1, 34.67, None),
        (8447.59, 30.13, 1.51),
        (422.38, d4, None),
        (0.0, -2.33, None),  # 5
        (84.54, 69.72, 1.51),
        (-102.78, d7, None),
        (118.04, 22.29, 1.59),
        (60.3, d9, None),
        (0.0, 11.26, 1.52),  # 10
        (0.0, 68.514, None),  # 11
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
out["length"] = None  # this program cannot calculate it
print(json.dumps(out))
