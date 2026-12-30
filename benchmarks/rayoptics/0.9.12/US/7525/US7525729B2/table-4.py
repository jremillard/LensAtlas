"""Zoom lens, 15 elements, 1 to 9.09 mm, f/1.89 to 2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17
    1: (0.163, 3.231, 1.068, 0.121),
    2: (2.383, 1.011, 0.329, 0.86),
    3: (3.183, 0.211, 0.945, 0.243),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -0.0151972, -0.003311, 0.0, 0.0),
    14: (0.0, -0.0200864, 0.0052417, -0.00643987, 0.00392173),
    22: (0.0, -0.0124986, 0.00315251, -0.00115177, 0.0),
}  # fmt: skip


def rows(d5, d10, d13, d17):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (11.80634, 0.154236, 1.84666),  # 1
        (4.00084, 0.620355, 1.497),
        (-21.42169, 0.034275, None),
        (4.12881, 0.470523, 1.883),
        (29.05648, d5, None),  # 5
        (29.05648, 0.077118, 1.883),
        (1.86982, 0.308472, None),
        (-2.02268, 0.077118, 1.883),
        (1.83873, 0.248372, 1.94595),
        (0.0, d10, None),  # 10
        (0.0, 0.224499, None),
        (2.74786, 0.338531, 1.58313),
        (-8.23034, d13, None),
        (4.43587, 0.226933, 1.6935),
        (-148.10278, 0.085687, 1.80518),  # 15
        (2.92765, 0.340279, 1.62041),
        (-2.92765, d17, None),
        (15.5408, 0.085687, 1.8042),
        (1.93642, 0.268834, None),
        (-3.17313, 0.085687, 1.6968),  # 20
        (0.0, 0.119961, None),
        (3.28811, 0.521678, 1.76802),
        (-2.43795, 0.119961, 1.84666),
        (-4.95573, 0.171373, None),
        (5.40931, 0.271353, 1.6968),  # 25
        (-10.87145, 1.296543, None),
        (0.0, 0.073691, 1.5168),
        (0.0, 0.171373, None),
        (0.0, 0.191938, 1.55232),
        (0.0, 0.171373, None),  # 30
        (0.0, 0.085687, 1.5168),
        (0.0, 0.137, None),  # 32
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
