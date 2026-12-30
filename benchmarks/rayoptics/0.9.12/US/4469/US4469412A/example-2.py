"""Zoom lens, 8 elements, 1 to 1.893 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16
    1: (1.183, 1.091756),
    2: (0.495, 1.312243),
    3: (0.034, 1.591803),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.13777, -0.002872, -1.56775, 0.426359),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (4.4342, 0.069, 1.6223),  # 1
        (0.6506, 0.215, None),
        (1.9345, 0.078, 1.49171),
        (1.7857, 0.003, None),
        (0.9298, 0.0871, 1.68893),  # 5
        (1.5693, d6, None),
        (1.2556, 0.077, 1.6968),
        (-7.5419, 0.003, None),
        (0.6695, 0.073, 1.60311),
        (1.3409, 0.096, None),  # 10
        (0.6362, 0.073, 1.51633),
        (1.798, 0.041, None),
        (7.9597, 0.069, 1.80518),
        (0.4573, 0.187, None),
        (9.4424, 0.057, 1.72825),  # 15
        (-1.452, d16, None),  # 16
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
