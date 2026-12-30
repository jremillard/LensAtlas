"""Zoom lens, 9 elements, 24.7 to 48.5 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d16, d17
    1: (22.0776, -0.0952, 40.1791),
    2: (9.496, 5.1324, 44.9393),
    3: (1.0978, 9.1324, 54.0301),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    3: (-0.2, 0.0054982, 2.2741e-06, -2.013e-08, 1.1281e-10, -7.0654e-13),
}  # fmt: skip


def rows(d7, d16, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (60.532, 1.6, 1.67025),  # 1
        (16.144, 0.03, 1.49712),
        (16.116, 7.5, None),
        (64.557, 1.8, 1.64),
        (36.204, 4.4, None),  # 5
        (24.794, 2.65, 1.80458),
        (36.34, d7, None),
        (31.301, 3.5, 1.58144),
        (-124.152, 3.4, None),
        (22.569, 4.0, 1.72),  # 10
        (-377.632, 0.75, None),
        (-50.19, 6.0, 1.86074),
        (20.303, 1.1, None),
        (52.134, 1.0, 1.84042),
        (19.29, 5.35, 1.60342),  # 15
        (-22.094, d16, None),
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[*terms],  # starts with r^2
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
