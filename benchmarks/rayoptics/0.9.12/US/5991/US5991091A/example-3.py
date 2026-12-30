"""Zoom lens, 11 elements, 28.96 to 77.29 mm, f/3.3 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d18, d19, d22
    1: (33.12, 0.5, 0.5, 3.0, 38.19503),
    2: (11.58, 0.5, 5.92, 15.16, 38.21796),
    3: (1.11, 0.5, 20.9, 23.0, 38.247),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, -6.408e-06, 3.942e-09, -5.969e-11, 1.461e-13),
}  # fmt: skip


def rows(d8, d15, d18, d19, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (110.17, 4.17, 1.51633),  # 1
        (-2117.13, 0.2, None),
        (103.76, 1.5, 1.8061),
        (20.14, 8.75, None),
        (-266.51, 1.3, 1.713),  # 5
        (43.7, 0.2, None),
        (30.26, 5.17, 1.76182),
        (218.91, d8, None),
        (32.16, 3.0, 1.7725),
        (-4632.05, 0.2, None),  # 10
        (15.67, 3.5, 1.8061),
        (31.54, 1.3, None),
        (54.37, 1.74, 1.80518),
        (12.3, 3.5, None),
        (0.0, d15, None),  # 15
        (63.66, 3.4, 1.60562),
        (-23.04, 1.65, 1.76182),
        (-54.0, d18, None),
        (0.0, d19, None),
        (-36.17, 1.3, 1.834),  # 20
        (220.37, 5.96, 1.60342),
        (-24.12, d22, None),  # 22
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
