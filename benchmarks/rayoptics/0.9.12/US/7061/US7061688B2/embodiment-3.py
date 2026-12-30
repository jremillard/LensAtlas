"""Zoom lens, 6 elements, 8.01 to 22.42 mm, f/3.6 to 5.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d13, d15
    1: (21.32, 13.87, -0.00372),
    2: (3.2, 29.83, -0.020787),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.02474, -8.64877e-05, -1.89488e-07, 1.26071e-08, -7.45148e-11),
    2: (-0.65411, -4.78927e-05, -3.45835e-06, 3.87776e-08, -1.08779e-11),
    10: (-1.17029, 2.24115e-07, -1.80341e-06, -7.38519e-07, -3.09217e-09),
    11: (-1.55133, 0.000645269, 7.99282e-06, -6.32758e-07, -5.58905e-09),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (33.331, 1.2, 1.8061),  # 1
        (5.716, 3.75, None),
        (11.497, 2.2, 1.92285),
        (18.944, d4, None),
        (0.0, 0.6, None),  # 5
        (6.506, 2.86, 1.5168),
        (-80.182, 2.48, None),
        (-12.075, 1.0, 1.80517),
        (10.898, 0.2, None),
        (7.768, 3.4, 1.72249),  # 10
        (46.635, 0.5, None),
        (26.831, 3.4, 1.51823),
        (-24.552, d13, None),
        (0.0, 1.1, 1.5168),
        (0.0, d15, None),  # 15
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
print(json.dumps(out))
