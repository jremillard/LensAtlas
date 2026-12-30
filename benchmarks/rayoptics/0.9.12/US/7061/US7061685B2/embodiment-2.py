"""Zoom lens, 5 elements, 5.94 to 11.32 mm, f/2.88 to 3.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11, d13
    1: (10.0, 1.88, 6.5, 1.645162),
    2: (4.95, 2.36, 8.41, 1.648669),
    3: (1.83, 2.44, 10.71, 1.649249),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.4512, 0.00286883, -7.56312e-05, 2.21524e-06, -2.94019e-08),
    6: (0.105429, -0.000583774, -1.82882e-06, -7.07247e-06, 2.1946e-07),
    9: (0.0, 0.00236157, 0.000305508, -3.90876e-05, 4.81403e-06),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (92.887, 1.2, 1.85),  # 1
        (4.252, 1.4, None),
        (7.594, 1.5, 1.84666),
        (28.518, d4, None),
        (0.0, 0.7, None),  # 5
        (4.46, 1.9, 1.7725),
        (-34.134, 0.2, None),
        (62.804, 0.9, 1.8331),
        (4.552, d9, None),
        (50.067, 1.3, 1.48749),  # 10
        (-7.978, d11, None),
        (0.0, 1.0, 1.51633),
        (0.0, d13, None),  # 13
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
