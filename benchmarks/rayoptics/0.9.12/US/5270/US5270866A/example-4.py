"""Zoom lens, 8 elements, 100 to 188.9 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d15
    1: (48.7, 37.06, 50.870284),
    2: (24.77, 32.86, 78.993857),
    3: (2.22, 48.4, 85.985966),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 7.735e-08, 1.374e-11, -6.777e-16, -9.742e-19),
}  # fmt: skip


def rows(d4, d12, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-466.09, 4.72, 1.744),  # 1
        (48.77, 7.37, None),
        (57.51, 10.49, 1.72825),
        (157.16, d4, None),
        (57.26, 9.09, 1.51633),  # 5
        (-174.24, 0.42, None),
        (42.61, 13.82, 1.51633),
        (184.25, 2.72, None),
        (-159.41, 8.67, 1.80518),
        (37.58, 2.56, None),  # 10
        (103.26, 4.99, 1.72825),
        (-88.34, d12, None),
        (-205.37, 10.95, 1.63636),
        (-65.07, 4.17, 1.60311),
        (333.79, d15, None),  # 15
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
