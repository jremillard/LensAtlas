"""Zoom lens, 8 elements, 8 to 22.2 mm, f/2.7 to 4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.4  # no value depends on it

POSITIONS = {  # d6, d12, d14, d16
    1: (17.19, 5.17, 4.12, -0.006225406),
    2: (7.84, 11.29, 3.67, -0.007968127),
    3: (2.49, 20.31, 3.01, -0.01928361),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -0.0002588, -2.03e-06, 0.0),
    9: (0.0, 0.00021482, 0.0, 0.0),
    13: (0.0, 0.00040156, -5.7537e-06, 3.7127e-08),
    14: (0.0, 0.00054638, -7.2888e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (29.268, 0.9, 1.883),  # 1
        (9.806, 1.74, None),
        (123.872, 0.9, 1.883),
        (17.456, 1.62, None),
        (14.55, 1.8, 1.84666),  # 5
        (55.59, d6, None),
        (0.0, 1.0, None),
        (8.556, 2.75, 1.6935),
        (-21.441, 0.2, None),
        (25.907, 2.74, 1.834),  # 10
        (-6.963, 1.44, 1.72825),
        (5.084, d12, None),
        (34.734, 2.78, 1.58913),
        (-21.73, d14, None),
        (0.0, 2.7, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
