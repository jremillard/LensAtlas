"""Zoom lens, 11 elements, 29 to 106.1 mm, f/4.6 to 5.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d13, d17, d21
    1: (30.011, 18.507, 2.8, 17.291, 39.358324),
    2: (6.248, 10.855, 6.159, 9.692, 60.192065),
    3: (1.3, 1.445, 11.997, 1.8, 92.268901),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (0.0, 1.9283e-05, 1.244e-08, 5.6478e-10, -3.643e-12, 3.7243e-15),
}  # fmt: skip


def rows(d6, d8, d13, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (134.7242, 2.2, 1.7432),  # 1
        (27.0438, 7.095, None),
        (-396.51, 1.9, 1.757),
        (47.8515, 0.15, None),
        (36.7245, 4.5, 1.84666),  # 5
        (124.1468, d6, None),
        (70.6094, 2.0, 1.48749),
        (42.979, d8, None),
        (44.5625, 1.5, 1.84666),
        (21.8587, 6.5, 1.713),  # 10
        (-92.4738, 0.15, None),
        (24.7297, 4.85, 1.48749),
        (0.0, d13, None),
        (0.0, 1.0, None),
        (-99.3764, 3.5, 1.80518),  # 15
        (-18.1253, 1.4, 1.762),
        (41.0559, d17, None),
        (80.3935, 4.0, 1.53996),
        (-39.4301, 0.15, None),
        (-91.1226, 1.6, 1.80518),  # 20
        (209.5212, d21, None),  # 21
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
