"""Zoom lens, 10 elements, 36 to 102.001 mm, f/2.63 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d18
    1: (27.034, 7.087161),
    2: (10.575, 16.89951),
    3: (0.8, 33.40944),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.412064, -6.36334e-06, -3.18857e-08, 3.93288e-11, -4.37658e-13),
    17: (-0.006337, 1.44468e-05, 1.0903e-07, -4.68677e-10, 2.95538e-12),
}  # fmt: skip


def rows(d4, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-77.426, 1.0, 1.835),  # 1
        (37.063, 1.958, None),
        (40.831, 3.925, 1.84666),
        (174.899, d4, None),
        (21.716, 6.452, 1.62004),  # 5
        (-328.224, 0.27, None),
        (25.296, 6.955, 1.62),
        (-36.867, 0.8, 1.7618),
        (150.371, 0.512, None),
        (533.144, 1.0, 1.8503),  # 10
        (12.879, 3.818, 1.497),
        (-212.922, 1.127, None),
        (0.0, 13.649, None),
        (107.999, 7.756, 1.80518),
        (-14.599, 1.0, 1.883),  # 15
        (-91.917, 4.744, None),
        (-16.046, 1.0, 1.8042),
        (-58.721, d18, None),  # 18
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
