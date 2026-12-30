"""Zoom lens, 11 elements, 1 to 7.54 mm, f/2.05 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d21
    1: (0.19, 2.18, 0.76, 0.43, 0.223027),
    2: (1.39, 0.98, 0.39, 0.8, 0.2135717),
    3: (2.1, 0.27, 0.85, 0.33, 0.2194686),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.0542644, -0.0109067, -0.0108029),
    17: (0.0, 0.0369499, -0.0411997, -0.189899),
    19: (0.0, 0.00508881, 0.356197, -0.707432),
}  # fmt: skip


def rows(d5, d10, d13, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (9.869, 0.1488, 1.80518),  # 1
        (2.81, 0.6364, 1.51633),
        (-9.2781, 0.0331, None),
        (2.565, 0.4298, 1.804),
        (11.1441, d5, None),  # 5
        (-18.9651, 0.0826, 1.883),
        (0.8429, 0.3192, None),
        (-1.472, 0.0826, 1.51742),
        (1.1074, 0.2893, 1.84666),
        (17.5299, d10, None),  # 10
        (0.0, 0.17, None),
        (1.3497, 0.4793, 1.58913),
        (-106.56, d13, None),
        (1.5714, 0.0826, 1.84666),
        (0.8573, 0.0264, None),  # 15
        (0.9262, 0.5455, 1.58913),
        (-3.56258, d17, None),
        (-5.1552, 0.0992, 1.8061),
        (6.52315, 0.4959, None),
        (0.0, 0.876, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
