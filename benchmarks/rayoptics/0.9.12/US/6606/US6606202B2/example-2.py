"""Zoom lens, 13 elements, 4.31 to 42.08 mm, f/1.65 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d12, d19, d22, d24
    1: (0.87, 20.58, 3.39, 3.45, 1.793645),
    2: (3.74, 17.71, 2.87, 3.97, 1.792267),
    3: (15.22, 6.22, 1.11, 5.73, 1.795484),
    4: (20.01, 1.44, 4.01, 2.84, 1.776616),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-1.6008, 6.4435e-05, -1.6747e-06, 8.1563e-08, -1.3535e-09),
    20: (1.9847, -0.00014203, -3.8896e-08, -3.3482e-09, -9.6537e-10),
}  # fmt: skip


def rows(d5, d12, d19, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (46.469, 1.4, 1.84666),  # 1
        (24.226, 7.19, 1.48749),
        (-211.816, 0.2, None),
        (21.693, 3.76, 1.7725),
        (67.659, d5, None),  # 5
        (92.075, 0.6, 1.834),
        (5.742, 2.33, None),
        (-16.244, 0.5, 1.883),
        (34.235, 0.57, None),
        (14.795, 2.02, 1.84666),  # 10
        (-20.997, 0.5, 1.48749),
        (59.229, d12, None),
        (0.0, 3.3, None),
        (12.258, 2.01, 1.8061),
        (147.057, 3.41, None),  # 15
        (19.465, 0.5, 1.84666),
        (6.946, 2.79, 1.48749),
        (-111.838, 1.22, None),
        (0.0, d19, None),
        (13.361, 2.45, 1.7433),  # 20
        (-16.742, 0.5, 1.84666),
        (-118.449, d22, None),
        (0.0, 3.6, 1.51633),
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
