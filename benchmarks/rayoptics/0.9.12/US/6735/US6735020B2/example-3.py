"""Zoom lens, 9 elements, 6.5 to 13 mm, f/2.8 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (11.16, 2.68, 5.11, 1.481773),
    2: (6.39, 11.54, 1.16, 1.477119),
    3: (1.93, 13.96, 2.01, 1.476638),
}

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10, A12
    2: (0.0, -0.00584197, -0.000649263, -8.82664e-07, -6.81704e-07, 1.92883e-08, -3.72731e-10),
    8: (0.0, 0.0181677, -6.77949e-05, 5.27603e-06, -4.38664e-08, -2.03598e-09, 0.0),
    15: (0.0, 0.0, -0.000277373, 2.57879e-05, -1.85356e-06, 4.94452e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (66.701, 1.0, 1.49171),  # 1
        (6.338, 1.64, None),
        (44.211, 0.8, 1.804),
        (7.579, 0.89, None),
        (9.062, 2.2, 1.58306),  # 5
        (-52.336, d6, None),
        (0.0, 0.0, None),
        (6.295, 2.2, 1.49171),
        (-22.489, 1.14, None),
        (-10.437, 0.9, 1.58306),  # 10
        (5.764, 0.65, None),
        (40.47, 0.5, 1.58306),
        (8.079, 2.0, 1.804),
        (-11.487, d14, None),
        (18.841, 1.6, 1.49171),  # 15
        (-107.205, d16, None),
        (0.0, 2.8, 1.51633),
        (0.0, d18, None),  # 18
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
