"""Zoom lens, 10 elements, 4.7 to 18.1 mm, f/2.8 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.23  # no value depends on it

POSITIONS = {  # d4, d8, d11, d18, d24
    1: (1.308, 18.544, 0.5, 2.396, 1.190655),
    2: (1.5, 7.394, 7.808, 6.046, 1.192619),
    3: (1.2, 0.727, 3.323, 17.499, 1.199365),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.00043287302, -2.3455601e-05, 6.1044666e-07, -7.3047026e-09),
    6: (0.0, 0.0003596687, -2.4537299e-05, 6.5258692e-07, -8.0900599e-09),
    18: (0.0, 0.00019355856, 3.7255767e-05, -7.1943922e-06, 0.0),
    19: (0.0, 2.0399908e-05, -1.5841416e-05, -2.3969077e-06, 6.2558678e-08),
    20: (0.0, 0.0020176156, -6.6245685e-05, 1.3610484e-06, 0.0),
}  # fmt: skip


def rows(d4, d8, d11, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (29.581, 0.9, 1.85),  # 1
        (8.967, 2.365, None),
        (0.0, 9.7, 1.84666),
        (0.0, d4, None),
        (-89.908, 1.1, 1.522),  # 5
        (9.503, 0.964, None),
        (11.195, 1.533, 1.80518),
        (35.938, d8, None),
        (41.873, 2.051, 1.67003),
        (-9.073, 0.892, 1.84666),  # 10
        (-18.353, d11, None),
        (0.0, 0.722, None),
        (7.528, 2.21, 1.48749),
        (92.758, 0.1, None),
        (9.446, 3.641, 1.75),  # 15
        (-5.823, 0.01, 1.514),
        (-5.823, 1.264, 1.84506),
        (4.32, d18, None),
        (-19.624, 2.719, 1.522),
        (-5.442, 0.6, None),  # 20
        (0.0, 1.667, 1.5168),
        (0.0, 0.556, None),
        (0.0, 0.833, 1.5168),
        (0.0, d24, None),  # 24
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
