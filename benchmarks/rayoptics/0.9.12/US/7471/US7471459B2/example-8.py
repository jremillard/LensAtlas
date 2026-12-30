"""Zoom lens, 6 elements, 7.904 to 22.84 mm, f/2.97 to 4.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (16.0, 3.47, 7.19),
    2: (4.96, 3.89, 12.46),
    3: (1.0, 5.15, 17.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.118, 0.000440772, -1.79165e-07, 6.84992e-08, -4.27115e-10),
    6: (-0.831, 0.000553954, -6.08508e-07, 1.25836e-06, -3.07335e-08),
    9: (0.0, 0.00186701, 9.48986e-05, -1.36654e-07, 1.56679e-06),
    10: (0.0, -7.43754e-05, 7.82756e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (50.852, 0.9, 1.8061),  # 1
        (5.799, 1.89, None),
        (9.201, 1.76, 2.00069),
        (16.258, d4, None),
        (0.0, -0.6, None),  # 5
        (5.636, 2.63, 1.7432),
        (11.974, 1.71, 1.80518),
        (4.09, 1.25, 1.58313),
        (13.539, d9, None),
        (18.182, 1.5, 1.52542),  # 10
        (-61.937, d11, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.49, None),  # 15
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
