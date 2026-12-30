"""Zoom lens, embodiment 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d21
    1: (0.17, 2.46, 0.85, 0.17, 0.6736942),
    2: (2.01, 0.62, 0.43, 0.59, 0.6852814),
    3: (2.53, 0.1, 0.85, 0.17, 0.7053904),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (-1.369, 0.01569, 0.0003612, 0.0),
    16: (-0.0789, -0.02803, 0.006339, 0.0),
    17: (-8.678, 0.03835, -0.02708, 0.0),
    19: (-54.09, 0.3075, -0.5259, 0.4678),
}  # fmt: skip


def rows(d5, d10, d13, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (14.78, 0.17, 1.92307),  # 1
        (4.01, 1.04, 1.834),
        (-19.47, 0.04, None),
        (3.02, 0.53, 1.804),
        (6.2, d5, None),  # 5
        (5.36, 0.12, 1.88299),
        (0.96, 0.49, None),
        (-1.13, 0.12, 1.60311),
        (1.59, 0.42, 1.84665),
        (-48.4, d10, None),  # 10
        (1.45, 0.53, 1.58913),
        (15.74, 0.17, None),
        (0.0, d13, None),
        (1.63, 0.13, 1.92286),
        (0.94, 0.0, None),  # 15
        (0.93, 0.76, 1.6691),
        (-3.43, d17, None),
        (-7.88, 0.12, 1.6691),
        (2.55, 0.18, None),
        (0.0, 0.86, 1.51633),  # 20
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
