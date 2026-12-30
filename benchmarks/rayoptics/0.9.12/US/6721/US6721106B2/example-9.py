"""Zoom lens, 7 elements, 4.5 to 12.7 mm, f/3.24 to 4.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d2, d6, d15, d17
    1: (3.0, 11.453, 1.898, 1.201349),
    2: (8.5, 2.003, 5.848, 1.199473),
    3: (4.979, 1.0, 10.372, 1.197536),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, 0.0013577, -0.00010949, 3.7797e-06),
    4: (0.0, 0.00065141, -0.00018413, 3.4984e-06),
    8: (0.0, -0.00030607, -1.2679e-05, -6.65e-07),
    13: (0.0, 0.0028699, 2.9442e-06, 1.4242e-05),
    15: (0.0, -0.00073341, 0.00014643, -3.61e-06),
}  # fmt: skip


def rows(d2, d6, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (21.24, 1.2, 1.7545),  # 1
        (5.872, d2, None),
        (8.946, 1.0, 1.62112),
        (4.431, 2.156, None),
        (7.067, 2.0, 1.84666),  # 5
        (9.677, d6, None),
        (0.0, 0.6, None),
        (5.559, 1.675, 1.57965),
        (13.046, 0.1, None),
        (6.192, 2.5, 1.48749),  # 10
        (-11.918, 0.203, None),
        (-14.208, 3.421, 1.7985),
        (21.481, 0.78, None),
        (14.579, 4.0, 1.7545),
        (12.388, d15, None),  # 15
        (0.0, 2.0, 1.5168),
        (0.0, d17, None),  # 17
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
