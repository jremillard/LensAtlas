"""Zoom lens, 5 elements, 7.2 to 20.9 mm, f/3.68 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (21.219, 3.0, 10.444739),
    2: (10.056, 8.546, 10.443566),
    3: (3.5, 17.985, 10.430904),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00013182, 3.056e-07, 2.1859e-08, -3.6833e-10, 2.7186e-12),
    10: (0.0, -0.0016031, -7.7021e-05, -1.5952e-06, 1.5892e-07, 4.3611e-09),
    11: (0.0, -0.00058651, -5.4302e-05, 2.3793e-06, -1.9977e-07, 1.669e-08),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (46.783, 1.62, 1.76743),  # 1
        (5.977, 2.9, None),
        (8.241, 2.28, 1.80518),
        (11.19, d4, None),
        (0.0, 1.5, None),  # 5
        (6.65, 2.965, 1.48749),
        (-105.715, 1.853, None),
        (-31.543, 1.716, 1.84506),
        (43.219, 0.668, None),
        (-193.216, 2.329, 1.51823),  # 10
        (-11.74, d11, None),
        (0.0, 4.0, 1.5168),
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
