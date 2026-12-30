"""Zoom lens, 8 elements, 1 to 1.889 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16
    1: (1.075, 1.143413),
    2: (0.454, 1.371821),
    3: (0.031, 1.665687),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.19528, -0.79827, 2.5129, -0.11062),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (7.2406, 0.078, 1.55963),  # 1
        (0.6019, 0.188, None),
        (1.25, 0.083, 1.49171),
        (1.25, 0.004, None),
        (0.8983, 0.072, 1.69895),  # 5
        (1.4305, d6, None),
        (1.0198, 0.08, 1.60311),
        (-8.9645, 0.004, None),
        (0.6294, 0.081, 1.51633),
        (1.7542, 0.085, None),  # 10
        (0.6201, 0.063, 1.51633),
        (1.01, 0.035, None),
        (27.7494, 0.086, 1.80518),
        (0.4672, 0.161, None),
        (2.2658, 0.064, 1.6668),  # 15
        (-1.3509, d16, None),  # 16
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
