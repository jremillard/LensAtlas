"""Zoom lens, 11 elements, 1 to 1.4 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d22
    1: (0.5273, 1.805955),
    2: (0.2227, 2.024232),
    3: (0.0226, 2.2244),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.0409896, 0.00593034, -0.0167327, 0.0157683),
}  # fmt: skip


def rows(d8, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (2.5388, 0.2441, 1.48749),  # 1
        (6.5644, 0.0049, None),
        (1.6844, 0.0879, 1.804),
        (0.6835, 0.415, None),
        (-9.7648, 0.0732, 1.804),  # 5
        (1.2853, 0.1992, None),
        (1.3068, 0.1367, 1.80518),
        (3.8921, d8, None),
        (6.6455, 0.2529, 1.834),
        (-2.7428, 0.127, None),  # 10
        (1.6557, 0.1499, 1.834),
        (27.9064, 0.0859, None),
        (-0.9111, 0.1445, 1.84666),
        (-1.662, 0.0327, None),
        (-2.4266, 0.1108, 1.50048),  # 15
        (-1.1002, 0.0273, None),
        (-16.1119, 0.1382, 1.84666),
        (1.4403, 0.0923, None),
        (-5.2884, 0.1465, 1.50048),
        (-0.9789, 0.0049, None),  # 20
        (4.5065, 0.1465, 1.51821),
        (-2.2867, d22, None),  # 22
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
