"""Zoom lens, 11 elements, 8.7995 to 48.5 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d12, d15, d21, d23
    1: (0.54, 16.32, 4.92, 3.18, 9.67, 2.381161),
    2: (15.42, 1.92, 4.44, 2.96, 9.89, 2.395712),
    3: (18.34, 2.44, 1.0, 2.62, 10.2, 2.434562),
    4: (0.54, 16.32, 4.92, 3.16, 9.68, 2.391275),
    5: (15.42, 1.92, 4.44, 2.72, 10.1, 2.436164),
    6: (18.34, 2.44, 1.0, 2.05, 10.8, 2.432777),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-2.4539, -6.738e-05, 3.4388e-08, 5.2155e-10, -2.6575e-11),
}  # fmt: skip


def rows(d5, d10, d12, d15, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (53.42, 0.9, 1.8467),  # 1
        (28.8, 5.83, 1.5891),
        (-97.26, 0.2, None),
        (24.92, 3.09, 1.5891),
        (54.72, d5, None),  # 5
        (23.41, 0.85, 1.7432),
        (9.879, 3.41, None),
        (-15.37, 0.85, 1.7432),
        (10.91, 2.72, 1.8467),
        (369.0, d10, None),  # 10
        (-16.05, 0.85, 1.7234),
        (-71.76, d12, None),
        (17.59, 3.55, 1.5891),
        (-48.58, 0.8, None),
        (0.0, d15, None),  # 15
        (16.24, 4.97, 1.4875),
        (-29.03, 0.2, None),
        (17.87, 0.85, 1.8467),
        (8.923, 1.19, None),
        (13.42, 3.43, 1.5891),  # 20
        (-119.9, d21, None),
        (0.0, 5.78, 1.5231),
        (0.0, d23, None),  # 23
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
