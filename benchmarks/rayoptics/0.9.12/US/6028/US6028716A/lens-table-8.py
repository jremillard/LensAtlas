"""Zoom lens, 10 elements, 28.84 to 102.9 mm, f/4.33 to 9.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d11, d13, d19
    1: (8.25, 3.89, 2.44, 7.56, 6.63702),
    2: (5.09, 6.21, 4.74, 2.56, 25.928687),
    3: (1.03, 7.23, 6.03, 0.97, 57.821383),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-0.135, -3.125e-06, -2.57e-08, -3.97e-11),
    10: (3.77316, -8.28e-05, -4.129e-07, -1.164e-08),
    13: (-2.97836, -0.0001, 2.62e-07, -1.139e-09),
}  # fmt: skip


def rows(d4, d8, d11, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-74.16, 1.1, 1.77249),  # 1
        (20.25, 1.12, None),
        (26.77, 2.2, 1.84665),
        (62.61, d4, None),
        (14.84, 1.8, 1.80609),  # 5
        (17.26, 4.1, 1.58913),
        (-19.94, 1.0, 1.84665),
        (-39.89, d8, None),
        (0.0, 2.0, None),
        (-19.68, 1.2, 1.80518),  # 10
        (-75.03, d11, None),
        (-5905.34, 4.3, 1.73077),
        (-15.04, d13, None),
        (-55.39, 1.2, 1.77249),
        (39.93, 2.29, None),  # 15
        (37.23, 3.0, 1.69894),
        (152.45, 3.0, None),
        (-41.23, 1.5, 1.77249),
        (91.48, d19, None),  # 19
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
