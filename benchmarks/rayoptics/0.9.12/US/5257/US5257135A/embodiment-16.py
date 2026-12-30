"""Zoom lens, 6 elements, 28.8 to 82.5 mm, f/4.6 to 5.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13
    1: (1.0, 26.237, 37.68014),
    2: (5.858, 11.564, 49.35163),
    3: (21.834, 1.5, 54.80552),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 5.7271e-06, -1.204e-08, 3.0524e-11, 0.0, 0.0),
    3: (0.0, -1.207e-06, -2.638e-08, 6.9558e-11, 0.0, 0.0),
    4: (0.0, -3.6144e-06, 1.6815e-09, 2.8233e-11, 0.0, 0.0),
    5: (0.0, 1.0896e-05, -2.7661e-07, 1.6531e-09, -6.8196e-12, 1.5593e-14),
    7: (0.0, -4.3856e-05, 3.2427e-07, 1.9815e-09, -1.58e-11, 3.0629e-14),
    8: (0.0, -7.3641e-05, 2.2588e-07, -1.0888e-09, -1.2742e-12, -2.7488e-14),
    10: (0.0, -1.7075e-05, 4.7819e-08, -2.4037e-09, 1.9222e-11, -5.4054e-14),
    12: (0.0, 3.2772e-05, 2.3001e-08, -1.0506e-09, 0.0, 0.0),
    13: (0.0, 9.8033e-05, 2.2288e-07, 2.6523e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d8, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (500.0, 1.547, 1.77551),  # 1
        (36.223, 0.987, None),
        (26.954, 7.0, 1.6968),
        (-115.007, d4, None),
        (2459.963, 1.567, 1.7725),  # 5
        (12.547, 4.91, None),
        (42.165, 2.675, 1.70055),
        (-1399.991, d8, None),
        (0.0, 1.901, None),
        (15.852, 4.987, 1.618),  # 10
        (-59.042, 5.372, None),
        (-46.398, 5.824, 1.84666),
        (125.497, d13, None),  # 13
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
