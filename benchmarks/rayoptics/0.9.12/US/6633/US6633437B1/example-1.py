"""Zoom lens, 9 elements, 7.13 to 20.74 mm, f/2.06 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.36  # no value depends on it

POSITIONS = {  # d2, d8, d16, d19, d21
    1: (0.6, 24.27, 5.76, 1.57, 2.002865),
    2: (2.14, 19.98, 5.93, 2.0, 1.996373),
    3: (7.6, 10.06, 6.76, 3.32, 2.00989),
    4: (14.65, 1.7, 9.38, 4.96, 2.004967),
    5: (16.18, 1.84, 9.92, 4.67, 2.004185),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.43134, -0.00024855, -8.0173e-06, 2.4656e-07, -8.5528e-09),
    17: (1.3914, -6.8845e-05, 2.435e-07, -1.3222e-08, 1.6634e-10),
}  # fmt: skip


def rows(d2, d8, d16, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (35.215, 3.7, 1.51633),  # 1
        (0.0, d2, None),
        (43.552, 1.1, 1.7495),
        (11.329, 4.47, None),
        (-93.546, 1.0, 1.6935),  # 5
        (13.702, 1.61, None),
        (15.92, 2.7, 1.84666),
        (61.68, d8, None),
        (0.0, 0.9, None),
        (0.0, 1.4, None),  # 10
        (9.378, 3.5, 1.883),
        (209.089, 0.2, None),
        (11.069, 2.15, 1.7433),
        (-21.135, 0.5, 1.84666),
        (5.994, 1.2, None),  # 15
        (0.0, d16, None),
        (16.383, 2.1, 1.8061),
        (-41.934, 0.8, 1.58144),
        (0.0, d19, None),
        (0.0, 3.39, 1.51633),  # 20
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
