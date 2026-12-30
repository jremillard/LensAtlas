"""Zoom lens, 18 elements, 4.4 to 59.78 mm, f/1.66 to 2.39. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d19, d35
    1: (0.78, 56.54, 2.05, 8.255684),
    2: (22.35, 27.94, 9.07, 8.25387),
    3: (31.21, 9.09, 19.06, 8.246652),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    31: (0.0, -2.0478e-06, 1.4135e-07, -2.1168e-10, 9.4777e-12),
}  # fmt: skip


def rows(d6, d13, d19, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (326.35, 1.8, 1.8466),  # 1
        (45.49, 4.18, None),
        (100.04, 6.53, 1.603),
        (-100.04, 0.1, None),
        (39.38, 7.19, 1.7725),  # 5
        (-556.54, d6, None),
        (68.04, 0.8, 1.8348),
        (15.6, 2.57, None),
        (-87.36, 0.8, 1.8348),
        (45.64, 2.01, None),  # 10
        (-20.62, 0.8, 1.8348),
        (11.38, 5.29, 1.80517),
        (-62.62, d13, None),
        (0.0, 2.1, None),
        (-65.14, 6.97, 1.71299),  # 15
        (-13.16, 1.0, 1.8466),
        (-23.68, 0.1, None),
        (42.28, 2.85, 1.816),
        (-137.18, d19, None),
        (-33.25, 0.81, 1.804),  # 20
        (11.39, 5.64, 1.8466),
        (86.8, 8.73, None),
        (-70.53, 2.13, 1.8348),
        (70.53, 1.0, None),
        (23.85, 1.0, 1.8348),  # 25
        (12.97, 8.04, 1.56732),
        (-42.93, 0.5, None),
        (57.47, 1.0, 1.8466),
        (13.24, 6.05, 1.62041),
        (-58.24, 0.1, None),  # 30
        (136.88, 3.61, 1.497),
        (-26.32, 0.0, None),
        (0.0, 21.0, 1.70154),
        (0.0, 6.75, 1.51633),
        (0.0, d35, None),  # 35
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
