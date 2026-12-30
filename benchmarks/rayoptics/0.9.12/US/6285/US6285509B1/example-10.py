"""Projection zoom lens for a liquid crystal projector, 13 elements, 53.7395 to 69.82 mm, f/1.8 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d15, d22, d26
    1: (15.94, 15.53, 11.17, 4.04, 12.0728),
    2: (6.71, 18.5, 7.81, 13.66, 12.0732),
    3: (1.1, 21.87, 4.96, 18.76, 12.0742),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.95682, 5.50527e-07, 1.9803e-11, -3.81162e-13, -1.30831e-16),
}  # fmt: skip


def rows(d8, d13, d15, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (103.418, 7.7, 1.66672),  # 1
        (618.272, 0.2, None),
        (127.652, 3.3, 1.49171),
        (34.874, 20.85, None),
        (-60.242, 2.6, 1.51633),  # 5
        (60.241, 2.65, None),
        (67.226, 5.65, 1.834),
        (317.496, d8, None),
        (119.27, 5.4, 1.7859),
        (-182.799, 9.05, None),  # 10
        (111.009, 8.45, 1.7859),
        (-44.894, 1.8, 1.84666),
        (-312.526, d13, None),
        (-63.074, 1.7, 1.51633),
        (80.273, d15, None),  # 15
        (6902.827, 2.3, 1.51742),
        (145.483, 4.4, None),
        (-522.549, 14.5, 1.72),
        (-31.435, 2.6, 1.80518),
        (-59.588, 0.2, None),  # 20
        (-2252.485, 3.3, 1.713),
        (-232.559, d22, None),
        (92.284, 9.25, 1.713),
        (-513.828, 9.9, None),
        (0.0, 45.0, 1.51633),  # 25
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
