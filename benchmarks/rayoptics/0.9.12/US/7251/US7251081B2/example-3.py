"""Zoom lens, 12 elements, 6.36 to 60 mm, f/2.8 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d26
    1: (1.5322, 23.54899, 8.21038, 2.38936, 1.716059),
    2: (15.54518, 7.89879, 4.01207, 16.12178, 1.716053),
    3: (22.13202, 2.9211, 3.22481, 22.9406, 1.71608),
}

ASPHERES = {  # surface: K, A6, A8
    8: (-2.4873, -4.7138e-07, 2.0348e-08),
    17: (-0.9252, 1.3938e-08, -1.0326e-08),
}  # fmt: skip


def rows(d5, d10, d15, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (47.2981, 1.2, 1.84666),  # 1
        (27.877, 3.4, 1.696797),
        (-609.3584, 0.1, None),
        (28.619, 2.3, 1.49782),
        (54.371, d5, None),  # 5
        (-131.5016, 1.2, 1.882997),
        (8.5445, 2.8, None),
        (-15.3114, 1.1, 1.5168),
        (11.6111, 2.3, 1.808095),
        (-294.9826, d10, None),  # 10
        (0.0, 0.5, None),
        (13.7503, 2.3, 1.5168),
        (-21.4402, 1.9, None),
        (-11.5906, 1.1, 1.84666),
        (-27.8389, d15, None),  # 15
        (103.909, 2.2, 1.80432),
        (-15.3357, 0.1, None),
        (7.3456, 3.6, 1.49782),
        (-16.7571, 1.1, 1.882997),
        (8.0735, d20, None),  # 20
        (34.7963, 1.9, 1.531717),
        (-56.1513, 5.2, None),
        (0.0, 1.6, 1.54437),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
