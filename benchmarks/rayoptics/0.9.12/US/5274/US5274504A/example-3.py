"""Zoom lens, 3 elements, 36.2 to 67.7 mm, f/4.63 to 8.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d6, d8
    1: (3.16, 1.0, 26.96, 4.451156),
    2: (3.58, 7.57, 12.84, 20.03321),
    3: (3.73, 8.18, 8.28, 35.53919),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000119, -9.71e-07, -1.28e-08, 0.0),
    5: (0.0, -3.74e-05, -2.4e-07, 2.72e-09, -7.32e-11),
    7: (0.0, -3.65e-06, 8.59e-08, 4.22e-10, 3.09e-12),
}  # fmt: skip


def rows(d2, d5, d6, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (29.7, 1.8, 1.80518),  # 1
        (18.01, d2, None),
        (0.0, 1.0, None),
        (276.31, 4.0, 1.49831),
        (-11.26, d5, None),  # 5
        (0.0, d6, None),
        (-14.5, 1.7, 1.6968),
        (-54.09, d8, None),  # 8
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
