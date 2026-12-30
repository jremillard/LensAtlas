"""Zoom lens, 11 elements, 5.1 to 48.7 mm, f/2.82 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d11, d16, d22, d24
    1: (0.5, 12.67, 5.59, 1.18, 2.301542),
    2: (13.31, 5.178, 1.65, 5.12, 2.296579),
    3: (23.516, 0.5, 0.2, 6.57, 2.307906),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.00034989, 2.955e-06, -3.9655e-08, 0.0),
    7: (0.0, 0.00026226, 1.2936e-05, 4.0863e-07, 0.0),
    13: (0.0, -0.00064004, -2.0905e-05, 1.424e-07, -1.7189e-07),
    14: (0.0, -0.00030103, -7.4213e-06, -1.0894e-06, -1.0624e-07),
    19: (0.0, -0.0047646, 0.00018766, -1.0271e-05, 2.2819e-07),
    20: (0.0, -0.0053163, 0.00022027, -1.3269e-05, 0.0),
}  # fmt: skip


def rows(d5, d11, d16, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (33.825, 0.8, 1.84666),  # 1
        (24.649, 2.772, 1.4931),
        (-463.265, 0.1, None),
        (22.909, 1.91, 1.48749),
        (55.909, d5, None),  # 5
        (69.207, 0.7, 1.7725),
        (8.157, 3.891, None),
        (-7.863, 0.6, 1.7725),
        (11.112, 0.137, None),
        (12.158, 1.142, 1.84666),  # 10
        (-26.794, d11, None),
        (0.0, 0.5, None),
        (5.8, 1.862, 1.59148),
        (796.451, 0.1, None),
        (8.439, 0.5, 1.84666),  # 15
        (5.171, d16, None),
        (5.002, 2.912, 1.48749),
        (-19.633, 0.1, None),
        (7.476, 0.72, 1.84963),
        (3.658, 0.5, None),  # 20
        (4.899, 2.295, 1.49659),
        (6.256, d22, None),
        (0.0, 3.4, 1.5168),
        (0.0, d24, None),  # 24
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
