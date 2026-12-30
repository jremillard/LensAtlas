"""Zoom lens, 10 elements, 4.8 to 23 mm, f/2.4 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d9, d10, d13
    1: (23.5, 0.8, 0.3, 11.9),
    2: (8.1, 4.6, 5.6, 6.9),
    3: (0.9, 18.0, 12.0, 0.1),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.46e-05, -6.68e-07, 3.09e-09),
    3: (0.0, 2.19e-05, 1e-06, -7.81e-10),
    9: (0.0, 2.77e-05, 2.05e-08, -1.74e-09),
    14: (0.0, -0.000132, 2.26e-07, -1.35e-11),
}  # fmt: skip


def rows(d4, d9, d10, d13):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-48.33, 0.63, 1.773),  # 1
        (11.94, 1.9, None),
        (42.15, 1.28, 1.805),
        (142.47, d4, None),
        (37.08, 0.42, 1.847),  # 5
        (15.49, 3.0, 1.734),
        (-93.8, 0.35, None),
        (20.15, 1.68, 1.72),
        (-71.59, d9, None),
        (0.0, d10, None),  # 10
        (-11.17, 1.19, 1.805),
        (-7.44, 0.42, 1.487),
        (22.81, d13, None),
        (21.27, 1.73, 1.773),
        (-19.74, 0.1, None),  # 15
        (-625.34, 0.42, 1.847),
        (8.07, 6.0, 1.773),
        (-35.23, 5.21, None),
        (0.0, 3.4, 1.517),
        (0.0, 1.77, None),  # 20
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
