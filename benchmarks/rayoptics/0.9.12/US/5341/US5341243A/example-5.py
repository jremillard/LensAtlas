"""Zoom lens, 12 elements, 1 to 7.6 mm, f/2.05 to 2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d22
    1: (0.2, 2.25, 1.71, 1.919493),
    2: (2.5, 1.13, 1.5, 2.132968),
    3: (4.04, 0.39, 2.15, 1.482403),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.028641, -0.007529, 0.0025511),
}  # fmt: skip


def rows(d5, d10, d13, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (11.329, 0.207, 1.80518),  # 1
        (4.462, 0.905, 1.51633),
        (-19.331, 0.037, None),
        (4.131, 0.641, 1.65844),
        (18.94, d5, None),  # 5
        (7.189, 0.132, 1.8061),
        (0.905, 0.38, None),
        (-1.352, 0.132, 1.51742),
        (1.352, 0.396, 1.80518),
        (-6.198, d10, None),  # 10
        (0.0, 0.283, None),
        (1.5581, 0.377, 1.58313),
        (1.851, d13, None),
        (5.722, 0.132, 1.84666),
        (2.771, 0.13, None),  # 15
        (18.607, 0.396, 1.51633),
        (-3.162, 0.028, None),
        (2.6, 0.773, 1.60311),
        (-2.015, 0.132, 1.84666),
        (-3.283, 0.566, None),  # 20
        (0.0, 0.754, 1.51633),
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
