"""Zoom lens, 10 elements, 46.144 to 77.2 mm, f/4 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d13, d14, d20
    1: (1e10, 5.54, 1.2, 13.04, 19.54),
    2: (1e10, 5.54, 1.2, 8.8, 30.47),
    3: (1e10, 5.54, 1.2, 2.04, 59.35),
    4: (2359.5, 5.04, 1.7, 13.04, 19.54),
    5: (2352.9, 5.04, 1.7, 8.8, 30.47),
    6: (2330.8, 5.03, 1.71, 2.04, 59.35),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.163e-07, 2.208e-09, 0.0),
    13: (0.0, 1.502e-05, 3.162e-08, 3.123e-11),
}  # fmt: skip


def rows(d6, d13, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (71.825, 2.0, 1.6784),  # 1
        (19.283, 6.62, None),
        (196.788, 2.6, 1.49),
        (-196.815, 1.97, None),
        (52.878, 2.83, 1.6777),  # 5
        (97.227, d6, None),
        (19.676, 3.2, 1.65378),
        (25.469, 10.65, None),
        (32.288, 3.41, 1.51633),
        (-33.824, 1.4, 1.80518),  # 10
        (406.932, 1.25, None),
        (-230.79, 2.2, 1.73077),
        (-30.094, d13, None),
        (0.0, d14, None),
        (-97.941, 3.7, 1.6),  # 15
        (-24.633, 1.08, None),
        (-39.228, 1.6, 1.78),
        (-99.335, 4.65, None),
        (-18.837, 2.0, 1.7725),
        (-90.523, d20, None),  # 20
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
