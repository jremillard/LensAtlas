"""Zoom lens, 13 elements, 1 to 13.72 mm, f/2.87 to 5.53. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d14, d21, d24, d26
    1: (0.17, 3.84, 1.52, 1.04, 1.5, 0.313512),
    2: (5.59, 0.44, 0.29, 2.04, 3.0, 0.300316),
    3: (6.53, 0.26, 0.19, 4.58, 1.41, 0.297401),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7
    15: (-0.0582469, -0.013891, 0.000757297, -0.00891734, 0.00688889),
}  # fmt: skip


def rows(d5, d13, d14, d21, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (13.538, 0.33, 1.8061),  # 1
        (5.876, 1.02, 1.496999),
        (174.059, 0.03, None),
        (6.224, 0.77, 1.696797),
        (31.54, d5, None),  # 5
        (9.879, 0.18, 1.882997),
        (1.787, 0.46, None),
        (6.216, 0.15, 1.882997),
        (1.861, 0.59, None),
        (-4.409, 0.14, 1.8061),  # 10
        (61.564, 0.02, None),
        (4.113, 0.37, 1.92286),
        (-13.257, d13, None),
        (0.0, d14, None),
        (1.837, 0.62, 1.583126),  # 15
        (60.337, 0.44, None),
        (8.527, 0.21, 1.595509),
        (1.974, 0.05, None),
        (3.006, 0.14, 2.0033),
        (1.37, 0.39, 1.712995),  # 20
        (-7.728, d21, None),
        (4.418, 0.41, 1.754998),
        (-3.797, 0.1, 1.834),
        (22.664, d24, None),
        (0.0, 0.14, 1.51633),  # 25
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
