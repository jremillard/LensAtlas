"""Zoom lens, 5 elements, 39.5 to 86.6 mm, f/4.93 to 10.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10
    1: (13.99, 8.757918),
    2: (7.6, 26.600038),
    3: (3.3, 52.926316),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.954, -8.5414e-05, -5.5834e-07, 5.022e-09, -5.2875e-11),
    2: (10.496, -3.5629e-05, -5.1437e-07, 1.2624e-08, -2.0548e-10),
    7: (0.0, 6.2259e-05, 1.3884e-06, -2.5428e-08, 1.9474e-10),
    8: (0.0, 1.1076e-05, 1.2035e-06, -2.2119e-08, 1.5124e-10),
}  # fmt: skip


def rows(d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (22.788, 1.7, 1.497),  # 1
        (28.834, 2.7, None),
        (29.89, 1.2, 1.80518),
        (16.019, 5.7, None),
        (39.063, 3.2, 1.51823),  # 5
        (-14.401, d6, None),
        (-133.0, 2.0, 1.497),
        (-133.664, 8.0, None),
        (-10.939, 1.1, 1.7432),
        (-24.956, d10, None),  # 10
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
