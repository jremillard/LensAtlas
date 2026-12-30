"""Zoom lens, 6 elements, 4.06 to 11.99 mm, f/2.85 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.2  # no value depends on it

POSITIONS = {  # d6, d11, d13, d15
    1: (10.11, 2.8, 3.16, 0.941344),
    2: (3.36, 1.5, 7.28, 0.895064),
    3: (0.8, 0.8, 12.09, 0.822721),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000234142, 7.67426e-06, -2.56088e-07, 2.79309e-09),
    13: (0.0, 0.00278101, 0.000202895, -2.75199e-05, 1.78365e-06),
}  # fmt: skip


def rows(d6, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-100.0, 1.0, 1.66532),  # 1
        (8.505, 1.15, None),
        (15.821, 1.0, 1.860657),
        (4.875, 0.7, None),
        (5.661, 2.0, 1.847),  # 5
        (10.0, d6, None),
        (4.475, 2.2, 1.603112),
        (-22.373, 0.5, None),
        (0.0, 1.2, None),
        (-4.034, 1.0, 1.847),  # 10
        (-10.445, d11, None),
        (5.711, 2.5, 1.517277),
        (-26.0, d13, None),
        (0.0, 3.0, 1.51633),
        (0.0, d15, None),  # 15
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
