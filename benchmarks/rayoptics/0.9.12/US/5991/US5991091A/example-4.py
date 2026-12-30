"""Zoom lens, 10 elements, 29.06 to 77.23 mm, f/3.4 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16, d17, d20
    1: (34.93, 0.5, 3.0, 38.114181),
    2: (12.18, 7.85, 13.25, 38.129546),
    3: (1.05, 20.98, 23.0, 38.16749),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -3.672e-06, -6.692e-09, 1.665e-11, -9.108e-14),
    20: (0.0, 5.944e-06, -5.897e-09, 9.551e-11, -1.921e-13),
}  # fmt: skip


def rows(d6, d16, d17, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (57.34, 1.5, 1.8061),  # 1
        (19.73, 9.09, None),
        (908.73, 1.3, 1.713),
        (41.87, 0.2, None),
        (31.66, 5.1, 1.76182),  # 5
        (175.18, d6, None),
        (33.01, 3.0, 1.7725),
        (-10140.21, 0.2, None),
        (16.64, 3.5, 1.8061),
        (35.32, 1.3, None),  # 10
        (69.48, 2.53, 1.80518),
        (12.9, 3.5, None),
        (0.0, 0.5, None),
        (65.28, 3.4, 1.60562),
        (-22.9, 1.51, 1.76182),  # 15
        (-52.6, d16, None),
        (0.0, d17, None),
        (-36.55, 1.3, 1.834),
        (-4131.82, 5.69, 1.60342),
        (-24.97, d20, None),  # 20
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
