"""Zoom lens, 15 elements, 1 to 9.63 mm, f/2.88 to 3.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d18, d21, d28
    1: (0.16, 4.68, 0.37, 1.35, 0.868656),
    2: (3.58, 1.27, 1.11, 0.62, 0.860311),
    3: (4.54, 0.31, 0.77, 0.96, 0.868457),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.301997, -0.00021167, -0.000422193, 0.0),
    23: (-1.74744, 0.0142518, -0.0013884, -0.00111439),
}  # fmt: skip


def rows(d5, d12, d18, d21, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (9.913, 0.25, 1.84666),  # 1
        (5.607, 0.97, 1.48749),
        (-35.345, 0.04, None),
        (4.785, 0.54, 1.696797),
        (13.699, d5, None),  # 5
        (11.253, 0.14, 1.834807),
        (1.258, 0.65, None),
        (-6.098, 0.12, 1.696797),
        (10.37, 0.09, None),
        (2.051, 0.54, 1.84666),  # 10
        (-30.428, 0.12, 1.834),
        (2.987, d12, None),
        (0.0, 0.48, None),
        (5.055, 0.36, 1.696797),
        (-3.928, 0.11, None),  # 15
        (4.309, 0.39, 1.583126),
        (-2.039, 0.11, 1.84666),
        (-7.34, d18, None),
        (-2.587, 0.34, 1.805181),
        (-1.496, 0.12, 1.603112),  # 20
        (3.421, d21, None),
        (3.28, 0.52, 1.58313),
        (-2.031, 0.04, None),
        (15.237, 0.45, 1.603112),
        (-2.694, 0.11, 1.84666),  # 25
        (10.88, 0.54, None),
        (0.0, 0.54, 1.51633),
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
