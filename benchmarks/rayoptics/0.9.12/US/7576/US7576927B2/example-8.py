"""Zoom lens, 8 elements, 6.62 to 31.92 mm, f/3.82 to 6.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d6, d13, d15
    1: (1.08, 16.18, 3.37, 4.47),
    2: (4.6, 8.04, 9.15, 6.07),
    3: (10.35, 1.25, 13.36, 10.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.954, -3.2164e-05, -1.17107e-06, 3.37096e-08, -3.95839e-10),
    2: (1.852, 2.70853e-06, -3.24208e-07, 2.39365e-09, 0.0),
    3: (-1.337, 0.000153272, 3.75051e-06, -2.58664e-07, 4.18276e-09),
    4: (-1.391, -2.69176e-05, 3.0362e-05, -1.45128e-06, 2.37199e-08),
    8: (-0.615, -0.000241219, -1.54777e-05, 4.02754e-06, -2.74462e-07),
    14: (1.437, 1.74789e-05, 4.967e-06, -3.76911e-07, 7.93541e-09),
}  # fmt: skip


def rows(d2, d6, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (27.07, 2.85, 1.497),  # 1
        (-31.995, d2, None),
        (-15.391, 0.79, 1.8061),
        (6.717, 1.51, None),
        (13.743, 1.68, 1.92286),  # 5
        (45.153, d6, None),
        (0.0, -0.2, None),
        (5.286, 1.54, 1.7432),
        (-41.141, 0.1, None),
        (8.319, 1.27, 1.57099),  # 10
        (86.109, 0.01, 1.56384),
        (86.109, 1.1, 1.80518),
        (3.328, d13, None),
        (17.711, 2.64, 1.52542),
        (-18.916, d15, None),  # 15
        (0.0, 0.81, 1.54771),
        (0.0, 0.57, None),
        (0.0, 0.47, 1.51633),
        (0.0, 0.62, None),  # 19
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
