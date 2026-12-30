"""Projection zoom lens, 15 elements, 23.26 to 39.43 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d12, d14, d17, d25, d31
    1: (3.33, 37.81, 14.13, 34.33, 3.0, 0.51, 7.191302),
    2: (3.33, 6.56, 29.55, 30.21, 11.08, 12.37, 7.042736),
    3: (3.33, 2.71, 5.0, 38.65, 12.2, 31.2, 6.748385),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.19e-06, -3e-08, 8.12e-11, -1.21e-13, 6.36e-17),
    4: (0.0, -1.17e-06, -4.29e-08, 9.41e-11, -1.62e-13, 5.21e-17),
}  # fmt: skip


def rows(d8, d10, d12, d14, d17, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (44.733, 5.3, 1.8061),  # 1
        (22.959, 8.14, None),
        (141.228, 3.65, 1.58313),
        (30.634, 14.8, None),
        (-28.975, 1.75, 1.497),  # 5
        (-100.843, 0.54, None),
        (-242.747, 3.4, 1.80518),
        (-71.436, d8, None),
        (-147.725, 3.7, 1.8061),
        (-63.523, d10, None),  # 10
        (106.121, 2.8, 1.48749),
        (695.425, d12, None),
        (71.148, 3.6, 1.83481),
        (437.97, d14, None),
        (82.379, 3.0, 1.497),  # 15
        (-326.102, 1.26, None),
        (0.0, d17, None),
        (-92.508, 1.25, 1.80518),
        (26.201, 7.35, 1.48749),
        (-40.587, 2.06, None),  # 20
        (-26.971, 1.4, 1.83481),
        (89.874, 6.6, 1.51633),
        (-36.904, 0.51, None),
        (110.525, 8.8, 1.497),
        (-35.376, d25, None),  # 25
        (155.701, 6.0, 1.8081),
        (-50.379, 1.8, 1.834),
        (-212.697, 3.1, None),
        (0.0, 44.02, 1.51633),
        (0.0, 21.0, 1.80518),  # 30
        (0.0, d31, None),  # 31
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
