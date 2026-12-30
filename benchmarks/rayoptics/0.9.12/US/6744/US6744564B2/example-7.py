"""Zoom lens, 6 elements, 1 to 2.851 mm, f/2.65 to 4.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (2.98, 0.56, 0.2),
    2: (0.93, 1.68, 0.3),
    3: (0.33, 3.07, 0.22),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.07559, 0.018175, -0.041479),
    6: (0.0, -0.076156, 0.013955, -0.23422),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-220.166, 0.15, 1.7725),  # 1
        (1.244, 0.44, None),
        (2.559, 0.4, 1.84666),
        (6.846, d4, None),
        (0.0, 0.27, None),  # 5
        (0.889, 0.55, 1.8061),
        (4.149, 0.15, 1.84666),
        (0.719, 0.11, None),
        (2.17, 0.4, 1.7725),
        (-8.691, d10, None),  # 10
        (2.917, 0.4, 1.48749),
        (-3.604, d12, None),
        (0.0, 0.18, 1.51633),
        (0.0, 0.33, 1.54771),
        (0.0, 0.18, None),  # 15
        (0.0, 0.17, 1.51633),
        (0.0, 0.27, None),  # 17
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
