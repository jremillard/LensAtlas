"""Zoom lens, 12 elements, 14.552 to 140.007 mm, f/3.77 to 4.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.73  # no value depends on it

POSITIONS = {  # d5, d13, d16, d18, d21, d23
    1: (0.778, 29.032, 10.019, 4.093, 14.116, 26.992142),
    2: (24.541, 8.977, 13.654, 2.113, 13.418, 47.883239),
    3: (46.406, 0.1, 20.0, 1.089, 11.011, 50.061336),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 8.1433e-07, 1.0353e-08, 5.3072e-11, 0.0),
    8: (0.0, 9.3299e-06, -3.4823e-08, -7.3408e-10, 4.7042e-12),
    15: (0.0, -2.8541e-05, -1.0861e-08, 5.2954e-10, -5.5308e-12),
    22: (0.0, 8.4723e-06, 1.4247e-08, -7.7053e-11, -3.9331e-14),
    23: (0.0, 2.3171e-05, 1.9749e-08, -9.1947e-11, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d18, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (95.816, 1.5, 1.84666),  # 1
        (57.08, 8.6, 1.60311),
        (-595.877, 0.1, None),
        (51.891, 5.0, 1.497),
        (159.655, d5, None),  # 5
        (60.918, 0.85, 1.801),
        (13.633, 6.759, None),
        (-30.855, 0.85, 1.744),
        (22.17, 0.1, None),
        (21.443, 4.7, 1.84666),  # 10
        (-37.46, 1.54, None),
        (-18.028, 0.75, 1.741),
        (-51.094, d13, None),
        (0.0, 1.132, None),
        (21.53, 3.75, 1.48749),  # 15
        (-30.476, d16, None),
        (-33.63, 0.75, 1.7725),
        (37.54, d18, None),
        (34.66, 4.369, 1.497),
        (-13.974, 0.6, 1.80518),  # 20
        (-20.668, d21, None),
        (24.634, 2.383, 1.60311),
        (66.482, d23, None),  # 23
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
