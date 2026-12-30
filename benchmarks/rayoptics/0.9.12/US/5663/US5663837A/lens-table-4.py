"""Zoom lens, 5 elements, 39 to 78 mm, f/4.1 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (11.77, 12.12552),
    2: (7.48, 23.43579),
    3: (2.01, 52.27528),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.5966, -0.0003019, -4.545e-06, -4.977e-10, -1.86e-10),
    4: (-0.7843, -0.0001532, -3.449e-06, 4.114e-08, 3.417e-11),
    8: (-0.7009, 3.928e-05, 3.371e-07, -2.399e-09, 2.805e-11),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (400.0, 1.5, 1.6727),  # 1
        (31.549, 0.3, None),
        (19.64, 3.3, 1.58518),
        (17.037, 2.3, None),
        (59.105, 3.4, 1.5186),  # 5
        (-10.847, 2.2, None),
        (0.0, d7, None),
        (-39.761, 2.3, 1.58518),
        (-20.501, 4.25, None),
        (-11.178, 1.5, 1.717),  # 10
        (-62.82, d11, None),  # 11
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
