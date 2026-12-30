"""Projection lens, 14 elements, 9.69 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.48  # no value depends on it

POSITIONS = {  # d6, d9, d27
    1: (18.59, 19.97, 0.006729636),
    2: (17.23, 21.33, 0.002779175),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-1.2, 0.00016977803, 1.9277078e-05, -6.1173583e-07, 3.2991797e-09, 1.1475018e-10, -3.5565871e-13, -1.9472121e-14, -1.6429126e-16, -3.9490861e-19, 7.9986501e-20, 0.0, 0.0, 0.0, 0.0),
    2: (-4.7978309, 0.00021189376, 9.7683723e-06, -1.1016386e-07, -4.8014509e-09, -6.1139883e-11, 4.4887829e-13, 3.8840552e-14, 6.193828e-16, 8.2256912e-18, -4.7141376e-19, 0.0, 0.0, 0.0, 0.0),
    19: (-1.0, 0.0, 2.3964874e-05, -4.5560093e-06, 1.2642946e-07, 4.2275418e-08, -3.0488724e-09, -2.9056328e-11, 6.1411881e-12, 1.0175896e-14, 1.6602866e-15, 1.6333718e-16, 1.0738784e-17, -1.1681298e-18, -1.0724859e-19),
    20: (-1.0, 0.0, 3.2906105e-05, -4.6542662e-06, 2.8824687e-07, 4.1290186e-09, 7.4391795e-10, -2.2621346e-10, 1.0319876e-11, 2.004638e-14, 1.9147093e-15, 1.0416743e-16, 1.4106586e-18, -6.5604184e-19, -9.4855253e-20),
}  # fmt: skip


def rows(d6, d9, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-71.429, 7.0, 1.491),  # 1
        (-360.503, 10.0, None),
        (37.267, 2.2, 1.5168),
        (23.378, 7.4, None),
        (127.155, 1.8, 1.84666),  # 5
        (17.129, d6, None),
        (-24.879, 1.5, 1.60311),
        (31.392, 6.0, 1.62004),
        (-35.434, d9, None),
        (41.63, 3.22, 1.84666),  # 10
        (-372.15, -1.0, None),
        (0.0, 8.33, None),
        (27.513, 1.2, 1.804),
        (17.241, 0.1, None),
        (17.374, 8.67, 1.48749),  # 15
        (-24.133, 1.5, 1.83481),
        (23.963, 7.85, 1.5168),
        (-28.409, 2.01, None),
        (2343.358, 3.2, 1.51007),
        (-199.988, 2.41, None),  # 20
        (-136.812, 1.5, 1.84666),
        (30.517, 7.61, 1.497),
        (-51.258, 0.4, None),
        (52.034, 8.62, 1.497),
        (-33.557, 12.2, None),  # 25
        (0.0, 26.3, 1.51633),
        (0.0, d27, None),  # 27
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
print(json.dumps(out))
