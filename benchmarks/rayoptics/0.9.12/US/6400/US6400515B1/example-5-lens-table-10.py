"""Zoom lens, 13 elements, 6.6 to 37.8 mm, f/4.11 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d26
    1: (0.5, 13.134, 3.925, 0.4, 6.032445),
    2: (7.99, 5.644, 2.101, 2.224, 6.053094),
    3: (13.134, 0.5, 0.2, 4.125, 6.023768),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.00017992, 2.1097e-06, -6.0366e-08, 0.0),
    7: (0.0, 0.00010422, 7.1873e-06, 6.7492e-07, 0.0),
    14: (0.0, 2.0982e-05, 1.0888e-05, -1.961e-06, 1.2639e-07),
    17: (0.0, -0.0008203, 2.7014e-05, -4.0805e-07, 0.0),
    18: (0.0, 0.00026263, 4.2079e-05, -4.9132e-07, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (33.893, 0.8, 1.8335),  # 1
        (20.854, 2.933, 1.48749),
        (3458.532, 0.1, None),
        (18.532, 2.028, 1.75409),
        (52.594, d5, None),  # 5
        (54.228, 0.75, 1.7725),
        (5.734, 3.716, None),
        (-9.442, 0.7, 1.51435),
        (10.231, 1.262, 1.8335),
        (82.356, d10, None),  # 10
        (0.0, 0.5, None),
        (12.294, 1.696, 1.70084),
        (-12.693, 1.0, 1.84666),
        (22.033, d14, None),
        (6.741, 5.913, 1.50423),  # 15
        (-9.98, 1.116, None),
        (-6.796, 1.0, 1.84666),
        (-127.113, 0.1, None),
        (12.962, 3.236, 1.61322),
        (-7.908, d20, None),  # 20
        (33.371, 0.8, 1.7545),
        (5.5, 0.66, None),
        (6.12, 1.747, 1.71069),
        (8.79, 1.0, None),
        (0.0, 3.4, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
