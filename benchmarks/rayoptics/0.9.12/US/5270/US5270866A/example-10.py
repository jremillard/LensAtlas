"""Zoom lens, 8 elements, 29.2 to 67.1 mm, f/3.4 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (13.16, 10.42, 8.807933),
    2: (3.0, 6.96, 22.60491),
    3: (2.25, 2.8, 39.18407),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 3.833e-05, -1.468e-05, -8.615e-08, 4.011e-10, -2.762e-12, 0.0, 0.0, 0.0),
    16: (0.0, -0.04502, -0.0001211, -2.423e-07, -2.279e-09, -7.527e-11, 6.036e-15, 8.063e-15, -4.076e-17),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-102.9, 1.82, 1.72),  # 1
        (21.35, 0.45, None),
        (16.73, 3.51, 1.68893),
        (32.21, d4, None),
        (27.3, 3.16, 1.57135),  # 5
        (-59.14, 0.43, None),
        (13.17, 2.65, 1.57135),
        (91.04, 0.6, None),
        (-42.82, 3.39, 1.84666),
        (15.57, 0.45, None),  # 10
        (32.62, 2.69, 1.68893),
        (-21.48, 1.27, None),
        (0.0, d13, None),
        (-29.25, 3.08, 1.68893),
        (-12.37, 2.11, None),  # 15
        (-43.38, 1.35, 1.66672),
        (-83.38, d17, None),  # 17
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
                coefs=[*terms],  # starts with r^2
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
