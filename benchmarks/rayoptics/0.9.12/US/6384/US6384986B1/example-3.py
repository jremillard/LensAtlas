"""Zoom lens, 6 elements, 36 to 70 mm, f/4.6 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (7.65, 12.484298),
    2: (5.17, 21.216743),
    3: (1.96, 43.208032),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000153755, 1.21626e-06, 2.30336e-08, -3.18818e-15),
    10: (0.0, 7.59815e-05, 3.10235e-07, 7.51687e-09, -1.01328e-11),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (13.792, 2.3, 1.51633),  # 1
        (53.872, 0.7, None),
        (-26.228, 1.0, 1.834),
        (41.932, 0.75, None),
        (-37.461, 2.0, 1.688931),  # 5
        (-36.83, 1.53, None),
        (28.041, 3.9, 1.51633),
        (-11.327, 0.6, None),
        (0.0, d9, None),
        (-37.656, 2.51, 1.73077),  # 10
        (-23.953, 4.13, None),
        (-8.822, 1.2, 1.712995),
        (-46.093, d13, None),  # 13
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
