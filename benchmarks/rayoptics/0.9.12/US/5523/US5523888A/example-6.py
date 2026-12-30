"""Zoom lens, 14 elements, 30.9 to 107.02 mm, f/3.5 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d12, d20, d26
    1: (5.7, 0.8, 2.8, 9.73, 6.481959),
    2: (3.69, 3.95, 8.15, 4.09, 24.01707),
    3: (0.81, 11.99, 7.07, 0.79, 53.14664),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (-0.2878, 2.06e-05, 1.344e-08, -7.158e-10),
}  # fmt: skip


def rows(d6, d11, d12, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (-63.65, 1.3, 1.7725),  # 1
        (50.97, 2.03, None),
        (35.27, 3.5, 1.80518),
        (-4607.45, 0.5, None),
        (-327.52, 1.2, 1.65844),  # 5
        (40.32, d6, None),
        (33.94, 1.0, 1.84666),
        (17.3, 2.9, 1.48749),
        (128.62, 0.3, None),
        (29.59, 2.8, 1.60311),  # 10
        (-48.87, d11, None),
        (0.0, d12, None),
        (-16.66, 0.85, 1.64769),
        (-69.94, 1.17, None),
        (-310.27, 0.8, 1.48749),  # 15
        (38.9, 2.68, 1.84666),
        (-43.33, 4.51, None),
        (38.7, 1.1, 1.84666),
        (13.51, 5.6, 1.58313),
        (-21.49, d20, None),  # 20
        (-75.0, 3.7, 1.84666),
        (-19.1, 0.2, None),
        (-20.77, 1.3, 1.8061),
        (63.09, 5.32, None),
        (-17.24, 1.5, 1.7859),  # 25
        (-50.0, d26, None),  # 26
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
