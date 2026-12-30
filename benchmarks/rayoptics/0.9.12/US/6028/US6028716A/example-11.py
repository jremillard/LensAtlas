"""Zoom lens, 11 elements, 28.84 to 101.06 mm, f/4.33 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d11, d16, d20
    1: (1.28, 12.25, 1.5, 12.88, 8.689379),
    2: (2.1, 7.33, 3.84, 5.14, 31.141484),
    3: (3.02, 0.79, 6.59, 0.8, 64.703022),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (4.465, -2.734e-05, -1.812e-07, 2.051e-09),
}  # fmt: skip


def rows(d2, d6, d11, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (89.26, 3.3, 1.51633),  # 1
        (-73.65, d2, None),
        (-43.75, 1.2, 1.804),
        (18.2, 1.66, None),
        (21.94, 3.0, 1.84665),  # 5
        (101.94, d6, None),
        (16.54, 0.9, 1.84665),
        (11.47, 4.8, 1.48749),
        (-22.49, 1.1, 1.84665),
        (-25.48, 0.8, None),  # 10
        (0.0, d11, None),
        (-24.98, 1.6, 1.80518),
        (-47.12, 1.6, None),
        (-35.21, 1.9, 1.65159),
        (-88.13, 3.5, 1.77249),  # 15
        (-15.9, d16, None),
        (-28.58, 2.1, 1.84665),
        (-19.52, 3.33, None),
        (-17.07, 1.8, 1.804),
        (93.48, d20, None),  # 20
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
