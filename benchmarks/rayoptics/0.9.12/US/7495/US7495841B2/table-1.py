"""Zoom projection lens, 13 elements, 15.87 to 30.57 mm, f/2.29 to 3.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.79  # no value depends on it

POSITIONS = {  # d2, d11, d15, d24, d26
    1: (1.31, 3.8, 22.98, 34.0, 0.5264702),
    2: (6.29, 2.24, 11.2, 42.36, 0.5415697),
    3: (4.09, 1.64, 1.0, 55.36, 0.556231),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (4.4908, 3.30822e-05, -1.12233e-07, 1.27961e-09, -7.91536e-12, 2.47526e-14),
    19: (0.0, 2.98111e-05, 2.98142e-08, -2.99724e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d15, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (158.374, 2.2, 1.5168),  # 1
        (-399.78, d2, None),
        (90.75, 2.0, 1.80139),
        (14.479, 5.42, None),
        (-33.586, 1.41, 1.8042),  # 5
        (37.086, 5.53, 1.58144),
        (-16.071, 0.8, None),
        (-13.582, 1.4, 1.8042),
        (-46.799, 0.2, None),
        (0.0, 2.71, 1.80518),  # 10
        (-33.21, d11, None),
        (-18.794, 1.4, 1.7495),
        (-27.562, 0.2, None),
        (0.0, 2.3, 1.497),
        (-50.122, d15, None),  # 15
        (25.357, 4.88, 1.56907),
        (-69.849, 8.9, None),
        (-26.214, 2.0, 1.80486),
        (-54.485, 5.06, None),
        (181.629, 4.04, 1.69895),  # 20
        (-25.547, 0.2, None),
        (-105.282, 1.2, 1.8061),
        (19.335, 6.38, 1.497),
        (-36.28, d24, None),
        (0.0, 3.0, 1.48745),  # 25
        (0.0, d26, None),  # 26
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
