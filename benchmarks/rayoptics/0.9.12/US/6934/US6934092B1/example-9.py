"""Zoom lens, 5 elements, 1 to 1.93 mm, f/3.5 to 4.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d9, d11, d13
    1: (3.32, 0.47, 0.42, 0.662536),
    2: (1.46, 0.17, 0.61, 0.670771),
    3: (0.43, 0.07, 0.81, 0.670603),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.31928, 0.00951923, -0.0243528, 0.0743365, -1.37594),
    11: (17.7845, 0.424155, 0.0271348, -0.000458833, -2.37309),
}  # fmt: skip


def rows(d8, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (26.066, 0.31, 1.834),  # 1
        (-13.666, 0.06, None),
        (5.337, 0.21, 1.84668),
        (2.606, 0.24, None),
        (2.465, 0.17, 1.719995),  # 5
        (1.075, 0.66, None),
        (1.265, 0.31, 1.834),
        (1.505, d8, None),
        (0.0, d9, None),
        (0.874, 1.04, 1.455999),  # 10
        (-4.633, d11, None),
        (0.0, 0.64, 1.51633),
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
