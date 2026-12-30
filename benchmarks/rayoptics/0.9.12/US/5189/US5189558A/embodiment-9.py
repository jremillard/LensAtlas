"""Zoom lens, 9 elements, 6.9 to 38.8 mm, f/2.06 to 2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d19
    1: (0.7, 13.6, 3.885, 4.696, 0.098514),
    2: (7.606, 6.694, 2.8, 5.78, 0.096146),
    3: (13.0, 1.3, 6.58, 2.0, 0.103089),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00036365, -6.6028e-06, -1.4291e-07),
    16: (0.0, -0.00027343, -8.5428e-06, 2.3185e-07),
}  # fmt: skip


def rows(d5, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (49.0, 1.2, 1.84666),  # 1
        (24.621, 4.1, 1.60311),
        (-87.7864, 0.2, None),
        (17.6736, 3.2, 1.60311),
        (58.6771, d5, None),  # 5
        (151.1492, 0.9, 1.6968),
        (7.1029, 2.65, None),
        (-11.0922, 0.8, 1.60311),
        (10.2657, 1.8, 1.84666),
        (94.4742, d10, None),  # 10
        (0.0, 1.7, None),
        (6.3725, 3.15, 1.6968),
        (-50.1345, 0.15, None),
        (27.7421, 2.7421, 1.84666),
        (5.0177, d15, None),  # 15
        (7.8414, 3.4, 1.60311),
        (-22.6625, d17, None),
        (0.0, 6.0, 1.51633),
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
