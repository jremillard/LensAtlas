"""Zoom lens, 9 elements, 5.99 to 21.08 mm, f/2.88 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d12, d15, d19
    1: (25.29, 4.17, 6.36, 1.385796),
    2: (7.5, 4.11, 15.53, 1.364296),
    3: (2.51, 3.65, 24.58, 1.34268),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.2952, 4.93678e-05, -1.03121e-06, 5.09531e-10, -3.75769e-11),
    10: (-0.723181, -0.000119087, -2.26946e-06, -1.80388e-07, -3.39752e-09),
}  # fmt: skip


def rows(d6, d12, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (27.109, 1.7, 1.882997),  # 1
        (10.667, 2.38, None),
        (56.02, 1.0, 1.882997),
        (8.807, 2.53, None),
        (13.612, 2.7, 1.84666),  # 5
        (62.331, d6, None),
        (0.0, 0.8, None),
        (8.84, 2.3, 1.583126),
        (-175.866, 0.97, None),
        (10.174, 2.89, 1.72727),  # 10
        (-11.872, 0.7, 1.72825),
        (5.796, d12, None),
        (19.49, 0.6, 1.804),
        (11.945, 2.07, 1.51633),
        (-43.377, d15, None),  # 15
        (20.962, 1.65, 1.583126),
        (0.0, 0.0, None),
        (0.0, 2.0, 1.51633),
        (0.0, d19, None),  # 19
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
