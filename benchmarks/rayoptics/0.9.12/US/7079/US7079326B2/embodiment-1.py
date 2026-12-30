"""Zoom lens, 8 elements, 5.97 to 16.88 mm, f/2.76 to 4.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (21.264, 2.913, 3.61, 1.000607),
    2: (8.776, 7.525, 3.605, 0.9983476),
    3: (1.5, 15.72, 3.101, 0.9788976),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.00028631, -5.00552e-06, 4.18669e-07, -2.46109e-08, 6.13238e-10, -1.7978e-12, -2.00092e-13, 2.66967e-15),
    8: (0.0, -7.56502e-05, -7.14045e-07, 7.72288e-09, -7.59411e-10, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 0.000363652, 1.13628e-05, 7.96657e-07, 3.84502e-08, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -9.59689e-05, 4.96504e-06, -2.21147e-07, 4.2523e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (20.817, 1.67, 1.7725),  # 1
        (7.903, 3.31, None),
        (-244.273, 1.61, 1.53048),
        (9.234, 2.74, None),
        (17.55, 2.14, 1.7174),  # 5
        (-5926.89, d6, None),
        (0.0, 1.0, None),
        (8.831, 1.75, 1.7433),
        (31.256, 0.54, None),
        (14.025, 3.67, 1.847),  # 10
        (5.0, 2.95, 1.4875),
        (56.891, 0.11, None),
        (69.906, 2.82, 1.53048),
        (-216.903, d14, None),
        (29.711, 1.62, 1.53048),  # 15
        (-133.022, d16, None),
        (0.0, 3.32, 1.5168),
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
