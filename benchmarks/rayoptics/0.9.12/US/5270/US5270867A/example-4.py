"""Zoom lens for compact cameras, 3 elements, 26.06 to 50.01 mm, f/11.24 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7
    1: (7.35, 35.51235),
    2: (10.97, 17.6079),
    3: (14.85, 7.526117),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 0.000477, 1.76e-06, -4.26e-06, 7.84e-07, -2.06e-08, 0.0),
    5: (-1.126, -0.000161, -3.62e-05, 6.11e-06, -5.64e-07, 2.59e-08, -4.65e-10),
    6: (-0.653, -4.84e-05, -1.57e-06, 5.42e-08, -1.43e-09, 1.87e-11, -9.57e-14),
}  # fmt: skip


def rows(d5, d7):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (-31.13, 1.4, 1.59),  # 1
        (66.6667, 1.3, None),
        (0.0, 1.98, None),
        (46.89, 3.6, 1.492),
        (-8.0, d5, None),  # 5
        (-11.6279, 2.0, 1.535),
        (-700.15, d7, None),  # 7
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
