"""Zoom lens, 12 elements, 1 to 9.57 mm, f/1.85 to 2.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d22
    1: (0.13, 3.22, 1.11, 0.82, 0.9089498),
    2: (1.92, 1.44, 0.5, 1.43, 0.9101019),
    3: (3.11, 0.25, 1.15, 0.86, 0.8348774),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.01421, 0.006464, -0.002421),
}  # fmt: skip


def rows(d5, d10, d15, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (4.946, 0.163, 1.80518),  # 1
        (3.033, 1.09, 1.58913),
        (-26.51, 0.032, None),
        (2.977, 0.327, 1.60311),
        (4.339, d5, None),  # 5
        (3.442, 0.098, 1.883),
        (1.034, 0.588, None),
        (-1.24, 0.082, 1.48749),
        (1.691, 0.295, 1.84666),
        (11.299, d10, None),  # 10
        (0.0, 0.245, None),
        (2.573, 0.59, 1.58313),
        (-2.662, 0.049, None),
        (-2.183, 0.114, 1.7859),
        (-4.267, d15, None),  # 15
        (4.143, 0.114, 1.84666),
        (1.549, 0.639, 1.51742),
        (-2.843, 0.024, None),
        (3.107, 0.278, 1.51633),
        (9.523, d20, None),  # 20
        (0.0, 0.819, 1.51633),
        (0.0, d22, None),  # 22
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
