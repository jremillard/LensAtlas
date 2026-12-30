"""Zoom lens, 6 elements, 5.8 to 17.41 mm, f/2.75 to 5.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (10.79, 4.12, 2.63, 0.99485),
    2: (1.8, 13.54, 1.35, 0.993114),
    3: (0.84, 15.94, 1.25, 0.977292),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.000280275, -2.88598e-06, 1.46272e-08),
    2: (-1.3925, 0.00185779, 1.54737e-05, 4.32845e-07),
    6: (-0.331345, -3.39723e-05, -6.42158e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (25.23, 1.3, 1.86),  # 1
        (4.416, 1.2, None),
        (6.152, 2.0, 1.84666),
        (11.714, d4, None),
        (0.0, -0.45, None),  # 5
        (4.045, 1.7, 1.86),
        (195.838, 0.6, 1.805181),
        (3.379, 0.64, None),
        (12.03, 1.3, 1.696797),
        (-14.496, d10, None),  # 10
        (18.026, 1.25, 1.603112),
        (-108.204, d12, None),
        (0.0, 1.9, 1.51633),
        (0.0, d14, None),  # 14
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
