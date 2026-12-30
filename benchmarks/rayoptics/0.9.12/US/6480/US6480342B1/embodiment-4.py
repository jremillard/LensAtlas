"""Zoom lens, 8 elements, 39.299 to 110.97 mm, f/4.76 to 10.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14
    1: (12.78, 9.2),
    2: (5.16, 36.52),
    3: (1.55, 73.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (15.062, 9.25997e-05, 4.55195e-07, 1.20971e-08, -2.91944e-10, 4.48131e-12),
    10: (-12.626, -4.7359e-05, -2.14851e-07, -1.10687e-08, 1.684e-10, -1.57352e-12),
}  # fmt: skip


def rows(d7, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (700.0, 1.35, 1.65844),  # 1
        (43.387, 0.1, 1.5254),
        (60.867, 3.97, None),
        (58.251, 1.7, 1.6727),
        (18.388, 8.44, 1.56384),  # 5
        (-14.685, 1.0, None),
        (0.0, d7, None),
        (-98.76, 1.3, 1.58313),
        (54.3, 0.3, 1.5254),
        (41.842, 1.25, None),  # 10
        (34.229, 3.71, 1.54814),
        (-43.523, 4.39, None),
        (-10.66, 1.55, 1.713),
        (-46.608, d14, None),  # 14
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
