"""Zoom lens, 7 elements, 39.131 to 101.809 mm, f/4.6 to 9.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (16.47, 7.172523),
    2: (7.85, 31.805339),
    3: (2.5, 71.581264),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-11.998, -1.42448e-05, -3.64309e-08, -3.68864e-09, 1.53652e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (15.404, 2.06, 1.60342),  # 1
        (24.519, 2.26, None),
        (-16.526, 1.5, 1.883),
        (21.017, 0.13, None),
        (19.014, 4.84, 1.58913),  # 5
        (-18.425, 0.1, None),
        (49.279, 3.34, 1.58913),
        (-21.326, 0.5, None),
        (0.0, d9, None),
        (-42.342, 2.83, 1.702),  # 10
        (-19.183, 2.74, None),
        (-17.728, 1.5, 1.7725),
        (-146.802, 3.62, None),
        (-16.287, 1.5, 1.48749),
        (-37.425, d15, None),  # 15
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
