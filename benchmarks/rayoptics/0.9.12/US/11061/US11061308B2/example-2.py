"""Projection zoom lens, 9 elements, 5.18 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6
    1: (3.24,),
    2: (3.1,),
    3: (3.46,),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.3857e-05, -7.4869e-09, 3.7381e-12),
    2: (0.0, -8.5468e-06, 4.2432e-08, -6.1728e-11),
    18: (-5.7661, -1.8813e-06, 4.8186e-09, -7.3622e-12),
    19: (-0.5864, 3.3312e-05, -3.6921e-08, 9.3453e-11),
}  # fmt: skip


def rows(d6):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (566.207, 3.0, 1.53116),  # 1
        (27.748, 9.77, None),
        (60.64, 1.8, 1.8515),
        (15.564, 11.35, None),
        (-43.254, 2.0, 1.84666),  # 5
        (-305.669, d6, None),
        (0.0, 45.0, 1.51633),
        (0.0, 2.0, None),
        (33.199, 3.8, 1.62004),
        (739.014, 0.1, None),  # 10
        (23.847, 3.68, 1.80518),
        (-69.862, 1.2, 1.8515),
        (25.546, 2.0, None),
        (0.0, 12.02, None),
        (33.473, 8.0, 1.497),  # 15
        (-12.868, 1.3, 1.85896),
        (-267.095, 4.02, None),
        (27.946, 9.0, 1.497),
        (-14.863, 3.0, None),
        (0.0, 23.0, 1.51633),  # 20
        (0.0, 3.0, None),  # 21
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
