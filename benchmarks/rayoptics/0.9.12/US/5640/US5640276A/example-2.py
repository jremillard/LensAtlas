"""Zoom lens, 11 elements, 39.1 to 145.5 mm, f/4.6 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d15, d19, d21
    1: (5.0, 16.307, 3.053, 6.987635),
    2: (19.933, 6.037, 9.42, 24.069028),
    3: (28.257, 1.501, 8.129, 63.367928),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 3.0725e-08, -2.4135e-10, 2.5687e-12, 0.0),
    10: (0.0, 4.825e-05, 8.1447e-08, -4.3664e-10, 1.1008e-12),
    18: (0.0, 1.1855e-05, 3.2106e-08, -4.4419e-10, 2.0139e-12),
}  # fmt: skip


def rows(d3, d15, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (27.394, 2.0, 1.80518),  # 1
        (21.53, 5.0, 1.48749),
        (75.081, d3, None),
        (-34.658, 1.5, 1.7725),
        (14.699, 1.16, None),  # 5
        (22.069, 3.0, 1.76182),
        (-55.983, 1.5, None),
        (0.0, 1.5, None),
        (63.591, 3.0, 1.51633),
        (-22.788, 1.32, None),  # 10
        (-20.907, 1.5, 1.7847),
        (49.572, 5.0, 1.51633),
        (-15.8, 0.2, None),
        (-74.219, 3.0, 1.51633),
        (-18.573, d15, None),  # 15
        (-78.402, 4.0, 1.80518),
        (-23.033, 1.88, None),
        (-18.324, 1.8, 1.7725),
        (316.732, d19, None),
        (-31.843, 2.0, 1.804),  # 20
        (-436.239, d21, None),  # 21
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
