"""Projection zoom lens, 9 elements, 5.18 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6
    1: (31.23,),
    2: (31.1,),
    3: (31.44,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 2.0387e-05, -1.4715e-08, 5.0859e-12, 1.2408e-15),
    2: (0.0, 9.305e-06, 5.6709e-08, -1.1147e-10, 0.0),
    13: (-0.1906, -2.2445e-05, 9.7313e-08, -1.3733e-10, 0.0),
    14: (-3.3181, -1.2712e-05, 8.4564e-08, -3.897e-11, 0.0),
}  # fmt: skip


def rows(d6):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (201.858, 3.0, 1.53116),  # 1
        (26.632, 14.01, None),
        (68.81, 1.8, 1.8515),
        (15.146, 10.67, None),
        (-49.175, 2.0, 1.84666),  # 5
        (-291.448, d6, None),
        (44.62, 3.8, 1.84666),
        (-164.721, 8.0, None),
        (0.0, 13.29, None),
        (-63.936, 4.5, 1.48749),  # 10
        (-12.748, 1.2, 1.8515),
        (-49.09, 3.19, None),
        (25.453, 6.6, 1.497),
        (-21.798, 0.1, None),
        (85.491, 1.0, 1.85025),  # 15
        (15.706, 8.5, 1.59522),
        (-32.547, 3.0, None),
        (0.0, 23.0, 1.51633),
        (0.0, 3.0, None),  # 19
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
