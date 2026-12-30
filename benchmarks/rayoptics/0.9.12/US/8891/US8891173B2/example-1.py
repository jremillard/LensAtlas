"""Zoom lens, 14 elements, 3.13 to 31.29 mm, f/1.85 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.16  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d22
    1: (0.76, 32.17, 9.79, 1.92, 3.17),
    2: (5.35, 16.65, 16.12, 2.37, 7.33),
    3: (28.69, 1.24, 1.81, 13.32, 2.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (-4.196, -3.07099e-05, -1.64983e-07, -1.6013e-10, -1.43564e-10, -8.16851e-13),
    15: (-2.7837, 0.00015307, -5.58131e-07, 2.1783e-08, 1.04301e-10, -8.89442e-12),
    16: (3.65082, 0.000123693, 1.41102e-07, 9.29048e-09, -6.61251e-11, -2.44948e-12),
    21: (-85.344, -4.18488e-05, 2.3804e-06, -2.37763e-07, -2.80011e-09, 5.1845e-10),
    22: (-0.995357, 0.000423761, -6.51217e-06, -1.54756e-07, 8.71311e-09, 3.65323e-10),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (79.758, 1.5, 1.84666),  # 1
        (34.961, 6.49, 1.60311),
        (521.626, 0.2, None),
        (37.597, 2.89, 1.7859),
        (122.714, d5, None),  # 5
        (-1207.244, 0.9, 1.804),
        (8.479, 2.82, None),
        (55.316, 0.8, 1.7433),
        (27.826, 1.08, None),
        (-33.365, 0.8, 1.7859),  # 10
        (18.979, 0.3, None),
        (16.922, 2.0, 1.92286),
        (194.905, d13, None),
        (0.0, d14, None),
        (13.179, 3.5, 1.58313),  # 15
        (-54.73, 5.09, None),
        (16.545, 0.5, 1.92286),
        (9.184, 1.78, None),
        (12.635, 2.44, 1.6968),
        (-24.112, d20, None),  # 20
        (-33.013, 0.5, 1.55332),
        (8.603, d22, None),
        (17.584, 1.26, 1.59282),
        (128.726, 0.3, None),
        (15.779, 0.5, 1.92286),  # 25
        (10.034, 2.95, 1.713),
        (-43.61, 2.5, None),
        (0.0, 1.86, 1.51633),
        (0.0, 1.15, None),
        (0.0, 0.5, 1.49),  # 30
        (0.0, 0.41, None),  # 31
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
