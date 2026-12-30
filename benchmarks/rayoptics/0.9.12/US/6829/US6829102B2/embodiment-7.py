"""Zoom lens, 8 elements, 5.97 to 16.87 mm, f/2.62 to 4.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (18.875, 1.887, 5.175, 0.9853378),
    2: (7.31, 7.14, 5.375, 0.9981673),
    3: (1.5, 18.785, 2.84, 0.9940657),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.000375046, -7.37622e-06, 4.22576e-07, -2.60845e-08, 5.93641e-10, -1.22582e-12, -1.85556e-13, 2.14071e-15),
    8: (0.0, -9.10992e-05, -2.61147e-07, -3.73517e-08, 7.83826e-10, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.000203369, -5.82413e-07, 5.4079e-07, -2.24755e-08, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 2.06221e-05, -4.65805e-06, 9.96942e-08, 1.77863e-09, 0.0, 0.0, 0.0, 0.0),
    16: (0.0, 4.49165e-05, -8.99826e-06, 2.28409e-07, 7.3749e-10, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (42.561, 1.2, 1.7725),  # 1
        (9.2, 2.09, None),
        (20.981, 1.32, 1.7433),
        (7.274, 2.96, None),
        (15.044, 2.6, 1.7174),  # 5
        (0.0, d6, None),
        (0.0, 1.0, None),
        (8.93, 1.75, 1.7433),
        (33.417, 1.9, None),
        (12.84, 2.53, 1.8467),  # 10
        (5.0, 2.99, 1.4876),
        (13.447, 0.33, None),
        (61.659, 1.42, 1.5891),
        (-24.532, d14, None),
        (20.245, 1.75, 1.5891),  # 15
        (210.323, d16, None),
        (0.0, 3.33, 1.5168),
        (0.0, d18, None),  # 18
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
