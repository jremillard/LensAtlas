"""Zoom lens, 6 elements, 4.5005 to 12.89995 mm, f/2.5948 to 4.5341. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d10, d12, d17
    1: (12.53354, 2.53628, 1.50721, 1.2092),
    2: (3.58255, 8.42336, 2.01017, 1.2092),
    3: (1.5, 16.33318, 0.95839, 1.2092),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00033003, -8.0541e-07, 1.0236e-07),
    6: (0.0, -0.00032647, -2.0657e-05, -1.2929e-06),
    9: (0.0, -0.0004601, -5.8571e-06, 2.1198e-06),
}  # fmt: skip


def rows(d4, d10, d12, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (20.9239, 0.5, 1.6935),  # 1
        (4.8243, 3.5, None),
        (6.2574, 1.705, 1.84666),
        (6.9719, d4, None),
        (0.0, 1.2, None),  # 5
        (4.4208, 1.9988, 1.8061),
        (50.0, 0.5, 1.80518),
        (3.8298, 0.5, None),
        (10.5816, 1.5384, 1.6935),
        (-29.27, d10, None),  # 10
        (10.3884, 2.4081, 1.48749),
        (-26.9384, d12, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.5, 1.54771),
        (0.0, 0.8, None),  # 15
        (0.0, 0.75, 1.51633),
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
