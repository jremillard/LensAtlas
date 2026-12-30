"""Zoom lens, 6 elements, 38.07 to 74.99 mm, f/4.5 to 8.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (9.72, 12.0123),
    2: (5.46, 26.991605),
    3: (2.75, 45.813132),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 0.0001256, 5.853e-07, 1.364e-08, 0.0),
    9: (0.0, 5.883e-05, 4.94e-07, -4.704e-09, 4.225e-11),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (14.25, 1.37, 1.516016),  # 1
        (18.84, 0.87, None),
        (-73.92, 1.0, 1.696797),
        (330.3, 4.13, None),
        (58.61, 1.0, 1.805181),  # 5
        (16.68, 0.96, None),
        (19.16, 3.08, 1.570989),
        (-12.43, d8, None),
        (-37.22, 2.37, 1.58306),
        (-23.96, 4.89, None),  # 10
        (-10.27, 1.31, 1.729157),
        (-49.74, d12, None),  # 12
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
