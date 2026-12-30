"""Zoom lens, 11 elements, 1 to 5.55 mm, f/1.8 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d17, d23
    1: (0.16, 1.27, 0.63, 0.887156),
    2: (1.9, 0.54, 0.45, 1.068004),
    3: (2.92, 0.11, 0.91, 0.607643),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (0.0, 0.07159, -0.02944, 0.005983),
}  # fmt: skip


def rows(d5, d10, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (10.015, 0.139, 1.78472),  # 1
        (3.705, 0.526, 1.51633),
        (-11.122, 0.021, None),
        (2.976, 0.354, 1.65844),
        (9.879, d5, None),  # 5
        (5.965, 0.086, 1.7495),
        (0.764, 0.256, None),
        (-0.933, 0.086, 1.51835),
        (1.295, 0.247, 1.84666),
        (-5.777, d10, None),  # 10
        (0.0, 0.14, None),
        (3.234, 0.333, 1.6968),
        (-1.828, 0.066, None),
        (-1.392, 0.086, 1.80518),
        (-3.313, 0.016, None),  # 15
        (1.964, 0.215, 1.51633),
        (3.373, d17, None),
        (2.595, 0.086, 1.80518),
        (1.296, 0.024, None),
        (1.428, 0.462, 1.60311),  # 20
        (-1.857, 0.537, None),
        (0.0, 0.645, 1.51633),
        (0.0, d23, None),  # 23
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
