"""Zoom lens of a video camera, 11 elements, 5 to 38.521 mm, f/1.47 to 2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.25  # no value depends on it

POSITIONS = {  # d10, d15, d17, d20, d22
    1: (1.0, 17.824, 5.122, 2.0, 6.731924),
    2: (12.3, 6.524, 1.579, 5.534, 6.681685),
    3: (16.312, 2.512, 5.122, 2.0, 6.631069),
    4: (1.0, 17.824, 5.102, 2.02, 6.732305),
    5: (12.7, 6.124, 1.258, 5.864, 6.653742),
    6: (16.312, 2.512, 3.922, 3.2, 6.623055),
    7: (1.0, 17.824, 5.083, 2.039, 6.73285),
    8: (13.23, 5.594, 0.907, 6.215, 6.621973),
    9: (16.312, 2.512, 2.846, 4.276, 6.577486),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    16: (-0.262041, 1.20363e-05, -3.02701e-06, 3.43684e-09, -4.80097e-10, 3.91467e-12, 1.16381e-13),
    17: (-65.528, 3.50783e-05, -2.39152e-06, -1.00707e-08, -1.60456e-10, 2.68262e-12, 8.36613e-14),
    20: (-0.0974558, 1.89064e-05, 3.52251e-06, -1.27121e-07, 2.17729e-09, -8.10168e-12, -2.28223e-13),
}  # fmt: skip


def rows(d10, d15, d17, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-96.865, 2.0, 1.60311),  # 1
        (61.868, 13.42, None),
        (67.112, 5.0, 1.51633),
        (-67.112, 0.2, None),
        (40.95, 1.2, 1.80518),  # 5
        (21.095, 0.04, None),
        (21.241, 6.2, 1.58913),
        (-169.025, 0.2, None),
        (16.09, 2.55, 1.60311),
        (28.707, d10, None),  # 10
        (17.51, 0.7, 1.6968),
        (5.792, 3.47, None),
        (-7.798, 0.7, 1.67003),
        (7.798, 2.65, 1.80518),
        (-340.78, d15, None),  # 15
        (14.582, 2.92, 1.60602),
        (-41.16, d17, None),
        (29.411, 0.7, 1.84666),
        (9.2, 4.37, 1.66547),
        (-17.766, d20, None),  # 20
        (0.0, 6.3, 1.51633),
        (0.0, d22, None),  # 22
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
print(json.dumps(out))
