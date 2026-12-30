"""Zoom lens, 9 elements, 6.62 to 45.6 mm, f/3.43 to 4.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.52, 15.36, 4.25, 5.35),
    2: (6.18, 7.81, 9.14, 6.32),
    3: (11.09, 0.76, 14.03, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 4.75351e-05, -1.00754e-07, 3.89832e-10, -1.49785e-12, 0.0),
    5: (0.0, 0.000413548, -3.58791e-06, 7.64333e-08, -4.12916e-10, 0.0),
    12: (0.0, -0.00101928, -1.59341e-05, -2.39747e-06, 2.31909e-07, 0.0),
    13: (0.0, 0.000779518, 2.444e-05, -3.75874e-06, 6.63439e-07, 0.0),
    17: (0.0, 0.00019652, 9.10322e-06, -4.54522e-07, 1.25377e-08, -1.61015e-10),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (50.0, 0.8, 1.94595),  # 1
        (26.814, 0.15, None),
        (16.614, 3.55, 1.6935),
        (-38.271, d4, None),
        (-18.68, 0.9, 1.8061),  # 5
        (31.457, 1.52, None),
        (-11.781, 0.65, 1.883),
        (11.281, 0.3, None),
        (15.787, 1.93, 1.94595),
        (-47.915, d10, None),  # 10
        (0.0, 0.5, None),
        (4.36, 2.57, 1.51633),
        (-19.946, 0.15, None),
        (5.69, 1.08, 1.48749),
        (6.517, 0.45, 2.00069),  # 15
        (3.303, d16, None),
        (20.215, 2.83, 1.58313),
        (-21.822, d18, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 22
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
