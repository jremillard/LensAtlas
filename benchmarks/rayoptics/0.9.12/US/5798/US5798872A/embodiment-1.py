"""Zoom lens, 9 elements, 4.8 to 14.4 mm, f/2.8 to 4.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.24  # no value depends on it

POSITIONS = {  # d2, d7, d11, d17
    1: (1.53999, 11.66566, 8.25015, 1.0),
    2: (8.31778, 4.88786, 5.81382, 3.43633),
    3: (11.20353, 2.00212, 1.5, 7.75015),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.00012573, -4.643e-06, 7.2449e-08),
    12: (0.0, -0.00030005, -3.9441e-07, -6.4617e-08),
}  # fmt: skip


def rows(d2, d7, d11, d17):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (30.2217, 3.2, 1.48749),  # 1
        (-404.5108, d2, None),
        (28.5136, 1.0, 1.7725),
        (5.627, 3.9224, None),
        (-25.7015, 1.0, 1.48749),  # 5
        (11.1428, 2.8, 1.72825),
        (69.3916, d7, None),
        (0.0, 1.0, None),
        (13.6604, 2.1169, 1.6968),
        (679.9383, 1.0, 1.56732),  # 10
        (12.3125, d11, None),
        (7.6136, 3.285, 1.713),
        (-113.6101, 0.15, None),
        (22.587, 0.9866, 1.84666),
        (7.0202, 0.8546, None),  # 15
        (23.7991, 2.2, 1.7725),
        (-19.5845, d17, None),
        (0.0, 4.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.1, 1.51633),  # 20
        (0.0, 4.22, 1.617),
        (0.0, 1.0, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.1997, None),  # 24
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
