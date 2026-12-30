"""Zoom lens, 10 elements, 39 to 145 mm, f/3.8 to 10.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d18
    1: (4.02, 17.32, 9.482624),
    2: (17.89, 8.42, 30.190708),
    3: (25.52, 1.9, 74.578477),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.1756, 4.4488e-05, 1.5494e-08, 8.7485e-11, 1.7197e-11),
    15: (0.574, 1.1289e-05, -1.3526e-07, 1.2966e-09, 0.0),
    17: (-0.8667, -3.2728e-06, 2.1171e-07, -2.0749e-09, 0.0),
}  # fmt: skip


def rows(d5, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-67.092, 1.2, 1.834),  # 1
        (25.741, 3.3, 1.54814),
        (-63.08, 0.2, None),
        (25.642, 3.8, 1.51742),
        (-92.552, d5, None),  # 5
        (0.0, 1.5, None),
        (-16.418, 1.2, 1.7725),
        (18.249, 4.0, 1.72825),
        (-23.817, 0.2, None),
        (71.095, 3.73, 1.56384),  # 10
        (-16.579, 0.99, None),
        (-14.267, 1.2, 1.80518),
        (73.82, 4.09, 1.6968),
        (-14.288, d14, None),
        (-65.77, 3.85, 1.80518),  # 15
        (-24.688, 2.88, None),
        (-13.055, 1.85, 1.72916),
        (97.231, d18, None),  # 18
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
