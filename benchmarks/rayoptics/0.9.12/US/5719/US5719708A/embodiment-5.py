"""Zoom lens, 13 elements, 9 to 71.38 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 14
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d13, d20, d25
    1: (1.5, 30.1516, 8.1486, 12.239694),
    2: (17.7038, 13.9482, 4.3038, 16.070076),
    3: (30.1528, 1.5, 8.3022, 12.095163),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (0.0, -7.3535e-05, -3.7092e-07, -1.5315e-09),
    21: (0.0, -6.6331e-05, -2.6794e-07, -2.6836e-09),
}  # fmt: skip


def rows(d5, d13, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (64.8796, 1.8, 1.81265),  # 1
        (37.0499, 5.3, 1.62032),
        (-300.9125, 0.1, None),
        (34.1165, 3.8, 1.43985),
        (114.5311, d5, None),  # 5
        (183.0792, 1.0, 1.65425),
        (15.2854, 3.52, None),
        (-50.4779, 1.0, 1.64254),
        (14.8228, 0.2, None),
        (15.3225, 2.2, 1.81265),  # 10
        (136.8865, 2.5, None),
        (-21.5253, 1.1, 1.64254),
        (-270.0894, d13, None),
        (0.0, 1.0, None),
        (14.5161, 1.8, 1.62032),  # 15
        (30.8071, 0.1, None),
        (10.7729, 2.1468, 1.62032),
        (-81.8844, 0.739, None),
        (127.6552, 0.8, 1.67158),
        (9.121, d20, None),  # 20
        (15.1686, 1.0, 1.67766),
        (10.353, 3.7253, 1.62032),
        (-55.1143, 0.1, None),
        (10.2309, 1.67, 1.63004),
        (7.78, d25, None),  # 25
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
