"""Zoom lens, 8 elements, 28.8 to 81.6 mm, f/3.4 to 8.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (14.81, 11.08, 8.176194),
    2: (7.91, 3.38, 32.19266),
    3: (1.0, 2.5, 49.37288),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 7.57e-06, 1.33e-08, -3.82e-10, -2.99e-11),
    15: (0.0, -9.62e-06, -1.46e-07, 4.57e-10, -6.22e-12),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-83.96, 1.7, 1.7725),  # 1
        (20.24, 3.04, None),
        (25.12, 4.75, 1.69895),
        (180.77, d4, None),
        (34.03, 3.44, 1.51633),  # 5
        (-79.83, 0.15, None),
        (16.19, 4.63, 1.56384),
        (-430.5, 0.49, None),
        (-49.84, 5.0, 1.84666),
        (14.22, 0.28, None),  # 10
        (17.59, 3.77, 1.585),
        (-22.5, 1.0, None),
        (0.0, d13, None),
        (-45.28, 3.23, 1.585),
        (-18.91, 4.06, None),  # 15
        (-12.77, 1.5, 1.71299),
        (-540.53, d17, None),  # 17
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
