"""Zoom lens, 14 elements, 7.7 to 494.9 mm, f/3.22 to 6.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.39  # no value depends on it

POSITIONS = {  # d7, d13, d14, d21, d23, d26, d28
    1: (1.142, 47.825, 19.286, 9.849, 4.297, 12.363, 2.034219),
    2: (93.043, 8.383, 5.941, 13.311, 12.205, 42.32, 2.043499),
    3: (145.113, 0.839, 3.798, 7.613, 60.368, 6.27, 2.036004),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.1197, -1.82e-05, -3.63e-07, 4.88e-09, -3.46e-11),
    15: (-0.4028, -8.98e-06, 0.0, 0.0, 0.0),
    16: (0.0, 6.74e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d13, d14, d21, d23, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (244.999, 3.323, 1.8348),  # 1
        (108.306, 11.258, 1.437),
        (1072.209, 0.449, None),
        (121.893, 9.371, 1.437),
        (1373.087, 0.449, None),  # 5
        (122.768, 7.437, 1.497),
        (471.47, d7, None),
        (140.014, 2.284, 1.8514),
        (12.843, 9.76, None),
        (-22.876, 1.502, 1.883),  # 10
        (-813.948, 0.441, None),
        (78.912, 3.141, 1.946),
        (-58.918, d13, None),
        (0.0, d14, None),
        (17.399, 4.436, 1.5533),  # 15
        (-136.593, 3.766, None),
        (26.925, 1.28, 1.9538),
        (15.999, 1.897, None),
        (33.038, 0.864, 1.9538),
        (22.735, 3.659, 1.497),  # 20
        (-52.794, d21, None),
        (332.698, 1.272, 1.4875),
        (50.549, d23, None),
        (40.201, 4.6, 1.4875),
        (-38.619, 1.687, 2.001),  # 25
        (-59.486, d26, None),
        (0.0, 1.512, 1.5168),
        (0.0, d28, None),  # 28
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
