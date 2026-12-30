"""Zoom lens, 4 elements, 3.3 to 9.9 mm, f/2.64 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

POSITIONS = {  # d4, d8, d10
    1: (16.652, 1.5, 3.309082),
    2: (6.592, 3.399, 3.308186),
    3: (0.8, 6.679, 3.306209),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0011057, -1.5152e-05, 0.0, 0.0),
    3: (0.0, -0.0017483, -1.4633e-05, -2.9685e-06, 2.1243e-07),
    4: (0.0, -0.0018154, -3.0003e-05, 0.0, 0.0),
    6: (0.0, -0.0007464, -6.265e-05, 1.2105e-05, -1.4787e-06),
    8: (0.0, 0.0034758, 7.464e-05, 7.1143e-05, -2.3207e-07),
}  # fmt: skip


def rows(d4, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (-31.042, 1.5, 1.4914),  # 1
        (4.012, 3.0, None),
        (23.226, 1.14, 1.84666),
        (104.309, d4, None),
        (0.0, 0.2, None),  # 5
        (3.487, 4.52, 1.4914),
        (-4.254, 1.0, 1.80518),
        (-14.493, d8, None),
        (0.0, 2.85, 1.54426),
        (0.0, d10, None),  # 10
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
