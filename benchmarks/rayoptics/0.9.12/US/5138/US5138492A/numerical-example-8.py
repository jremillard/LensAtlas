"""Video lens, 10 elements, 1 to 5.7 mm, f/2 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d19
    1: (0.23, 1.73, 0.8, 0.6803089),
    2: (1.31, 0.65, 0.3, 1.170598),
    3: (1.77, 0.18, 0.8, 0.6900512),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.064745, 0.0035672, -0.031136),
    17: (0.0, -0.028575, 0.049353, -0.34225),
}  # fmt: skip


def rows(d5, d10, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (11.7467, 0.136, 1.80518),  # 1
        (2.97, 0.5136, 1.60311),
        (-7.339, 0.0302, None),
        (2.1859, 0.3172, 1.7725),
        (5.6298, d5, None),  # 5
        (-128.7751, 0.0755, 1.7859),
        (0.7747, 0.3215, None),
        (-1.1398, 0.0755, 1.51742),
        (1.1398, 0.2417, 1.84666),
        (23.6055, d10, None),  # 10
        (0.0, 0.18, None),
        (1.5626, 0.423, 1.58313),
        (-8.0568, d13, None),
        (2.2319, 0.0755, 1.84666),
        (0.9784, 0.0346, None),  # 15
        (1.1519, 0.5136, 1.58313),
        (-2.1947, 0.7553, None),
        (0.0, 0.8459, 1.51633),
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
