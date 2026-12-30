"""Zoom lens, 12 elements, 4.1 to 14.1 mm, f/4.1 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.2  # no value depends on it

POSITIONS = {  # d5, d13, d22, d26
    1: (0.8, 4.358, 1.0, 0.88134),
    2: (2.143, 1.606, 3.852, 0.879324),
    3: (8.69, 0.35, 5.508, 0.877659),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.00014369, 1.979e-05, -1.5019e-07, 4.0488e-09, -1.6614e-09),
    21: (0.0, -0.0074934, 0.0018143, -0.0023089, 0.00092684, -0.0001457),
}  # fmt: skip


def rows(d5, d13, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (20.833, 0.8, 1.84666),  # 1
        (14.925, 2.7, 1.58913),
        (186.013, 0.1, None),
        (23.993, 1.7, 1.6228),
        (68.71, d5, None),  # 5
        (41.212, 0.8, 1.78831),
        (2.719, 1.35, None),
        (-20.759, 0.8, 1.78831),
        (8.362, 0.05, None),
        (5.009, 1.5, 1.75),  # 10
        (-128.66, 0.05, None),
        (82.283, 0.8, 1.80741),
        (26.63, d13, None),
        (0.0, 0.35, None),
        (3.483, 2.2, 1.6779),  # 15
        (-4.17, 0.15, None),
        (-3.558, 0.8, 1.80518),
        (-63.536, 0.1, None),
        (13.447, 1.0, 1.58144),
        (-11.678, 0.25, None),  # 20
        (-7.226, 1.15, 1.78831),
        (-18.72, d22, None),
        (0.0, 4.3, 1.5168),
        (0.0, 0.4, None),
        (0.0, 1.5, 1.5168),  # 25
        (-7.521, d26, None),  # 26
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
