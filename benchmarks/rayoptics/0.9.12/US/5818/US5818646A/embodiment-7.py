"""Zoom lens, embodiment 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d20
    1: (0.17, 2.39, 0.93, 0.17, 0.8737767),
    2: (1.96, 0.6, 0.45, 0.64, 0.9020118),
    3: (2.46, 0.1, 0.93, 0.17, 0.9072988),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-1.21, 0.008608, -0.03275, 0.008391, -0.007306),
    12: (-426.4, 0.004438, -0.03434, 0.0, 0.0),
    16: (-86.64, -0.02633, 0.1315, -0.1822, 0.07972),
    17: (-152.9, 0.09781, -0.1234, 0.0, 0.0),
    18: (-27.19, 0.2309, -0.158, 0.04776, 0.0),
}  # fmt: skip


def rows(d5, d10, d13, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (17.63, 0.17, 1.92286),  # 1
        (3.73, 0.96, 1.804),
        (-14.0, 0.04, None),
        (2.91, 0.47, 1.834),
        (6.27, d5, None),  # 5
        (5.66, 0.12, 1.88299),
        (0.97, 0.46, None),
        (-1.14, 0.12, 1.71999),
        (1.33, 0.46, 1.84665),
        (-7.71, d10, None),  # 10
        (1.66, 0.49, 1.58312),
        (-19.39, 0.17, None),
        (0.0, d13, None),
        (1.64, 0.12, 1.92286),
        (0.92, 0.65, 1.6779),  # 15
        (-4.74, d16, None),
        (-5.9, 0.12, 1.6935),
        (3.95, 0.18, None),
        (0.0, 0.85, 1.51633),
        (0.0, d20, None),  # 20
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
