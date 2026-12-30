"""Zoom lens, 11 elements, 20.5 to 34.48 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d22
    1: (22.92, 36.425813),
    2: (10.32, 42.988441),
    3: (0.78, 51.34757),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.42e-06, -2.27e-09, 4.11e-12, -4.47e-16),
}  # fmt: skip


def rows(d8, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (65.3, 2.1, 1.6968),  # 1
        (19.79, 9.04, None),
        (217.5, 3.49, 1.60311),
        (-93.53, 2.17, None),
        (-70.55, 2.89, 1.7859),  # 5
        (31.34, 5.15, None),
        (40.34, 3.62, 1.80518),
        (400.48, d8, None),
        (45.58, 5.85, 1.7725),
        (-263.0, 2.0, None),  # 10
        (53.88, 5.85, 1.8061),
        (-55.05, 2.14, None),
        (-27.41, 3.61, 1.84666),
        (246.01, 1.32, None),
        (-1209.01, 3.65, 1.60311),  # 15
        (-49.48, 1.42, None),
        (436.16, 1.7, 1.834),
        (31.96, 1.63, None),
        (-146.93, 2.44, 1.48749),
        (-24.71, 0.1, None),  # 20
        (305.07, 2.69, 1.48749),
        (-39.35, d22, None),  # 22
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
