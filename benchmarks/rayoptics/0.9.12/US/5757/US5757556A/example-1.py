"""Zoom lens, 6 elements, 28.12 to 56.29 mm, f/4 to 8.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (9.39, 6.858179),
    2: (4.24, 20.29418),
    3: (1.3, 35.61193),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0001749, 2.909e-06, -1.368e-08, 0.0),
    10: (0.0, -5.095e-05, 2.568e-07, -9.24e-09, 2.506e-11),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (13.91, 1.63, 1.517417),  # 1
        (16.6, 0.76, None),
        (-148.98, 1.38, 1.6779),
        (103.5, 3.04, None),
        (50.9, 1.25, 1.84666),  # 5
        (21.14, 1.19, None),
        (26.78, 3.39, 1.583126),
        (-11.21, d8, None),
        (-30.61, 2.63, 1.6727),
        (-18.88, 4.13, None),  # 10
        (-10.31, 1.38, 1.743198),
        (-83.96, d12, None),  # 12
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
