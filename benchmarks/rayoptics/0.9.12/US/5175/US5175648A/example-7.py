"""Zoom lens, 10 elements, 29.06 to 78.24 mm, f/3.26 to 7.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (10.43, 9.75, 8.471156),
    2: (5.17, 5.51, 23.17876),
    3: (0.6, 3.2, 44.13741),
}

ASPHERES = {  # surface: K, A4, A6
    10: (7.54213, 3.15571e-05, 2.18836e-07),
    14: (4.28313, 6.18115e-05, 4.35094e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-53.003, 1.0, 1.7725),  # 1
        (55.097, 0.2, None),
        (28.754, 1.0, 1.8061),
        (15.468, 1.86, None),
        (19.039, 5.0, 1.6727),  # 5
        (111.927, d6, None),
        (21.925, 3.5, 1.51633),
        (-124.298, 0.3, None),
        (27.197, 1.5, 1.492),
        (32.606, 1.0, None),  # 10
        (90.111, 1.58, 1.80518),
        (19.39, 6.57, 1.51823),
        (-19.137, d13, None),
        (-34.537, 1.5, 1.492),
        (-37.893, 1.0, None),  # 15
        (-499.664, 5.5, 1.72825),
        (-33.715, 3.4, None),
        (-11.741, 1.2, 1.741),
        (230.627, d19, None),  # 19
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
