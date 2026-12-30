"""Zoom lens, 8 elements, 39.262 to 110.687 mm, f/4.76 to 10.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15
    1: (12.77, 8.859076),
    2: (5.63, 32.74788),
    3: (1.56, 71.14175),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (2.016, -0.000102484, -6.9414e-07, 1.98592e-09, -1.51044e-10, 1.75963e-12),
    11: (-12.626, -5.24756e-05, -5.68158e-07, 5.9637e-09, -1.37564e-10, 6.36714e-13),
}  # fmt: skip


def rows(d8, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (743.179, 1.34, 1.7432),  # 1
        (55.009, 0.5, None),
        (31.611, 2.0, 1.52542),
        (30.922, 3.23, None),
        (55.619, 2.12, 1.62004),  # 5
        (14.705, 7.43, 1.56384),
        (-14.705, 1.0, None),
        (0.0, d8, None),
        (-163.4, 1.3, 1.58313),
        (77.784, 0.3, 1.5254),  # 10
        (59.936, 1.33, None),
        (49.749, 4.0, 1.58144),
        (-64.921, 4.45, None),
        (-10.794, 1.55, 1.713),
        (-45.518, d15, None),  # 15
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
