"""Zoom lens, 9 elements, 1 to 5.56 mm, f/1.8 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19
    1: (0.07, 1.86, 1.02, 0.942403),
    2: (1.82, 0.8, 0.72, 1.240801),
    3: (2.84, 0.17, 1.07, 0.894428),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.05039, -0.01106, -0.008906),
    17: (0.0, 0.015173, -0.0002283, -0.1239),
}  # fmt: skip


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (9.344, 0.139, 1.80518),  # 1
        (3.763, 0.494, 1.60311),
        (-19.161, 0.021, None),
        (2.839, 0.322, 1.61271),
        (7.726, d5, None),  # 5
        (5.496, 0.086, 1.7495),
        (0.772, 0.308, None),
        (-1.09, 0.086, 1.53172),
        (1.229, 0.247, 1.84666),
        (-5.94, d10, None),  # 10
        (0.0, 0.082, None),
        (1.647, 0.301, 1.51633),
        (-11.28, d13, None),
        (2.141, 0.086, 1.84666),
        (1.003, 0.016, None),  # 15
        (1.062, 0.462, 1.60311),
        (-2.433, 0.537, None),
        (0.0, 0.645, 1.51633),
        (0.0, d19, None),  # 19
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
