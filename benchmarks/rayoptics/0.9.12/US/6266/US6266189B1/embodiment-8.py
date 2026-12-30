"""Zoom lens, 14 elements, 22.6 to 80.7 mm, f/3.57 to 4.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d20, d26
    1: (1.696, 9.368, 7.384, 32.052936),
    2: (13.804, 4.115, 3.742, 45.577775),
    3: (21.178, 1.069, 2.663, 56.86071),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, 2.7748e-05, 0.0, 0.0, 0.0, 0.0),
    23: (0.0, 2.5095e-05, 0.0, 0.0, 0.0, 0.0),
    25: (0.0, -7.6769e-05, -2.1795e-07, 5.7736e-10, -5.2121e-12, 2.7373e-14),
}  # fmt: skip


def rows(d5, d14, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (701.858, 1.339, 1.84666),  # 1
        (50.822, 6.3, 1.61272),
        (-142.661, 0.118, None),
        (33.789, 3.937, 1.834),
        (86.386, d5, None),  # 5
        (39.339, 1.102, 1.834),
        (11.226, 4.804, None),
        (-26.223, 2.126, 1.78472),
        (-15.872, 1.024, 1.7725),
        (41.165, 0.118, None),  # 10
        (22.587, 3.071, 1.78472),
        (-27.632, 1.102, None),
        (-18.584, 1.024, 1.81554),
        (321.763, d14, None),
        (0.0, 1.496, None),  # 15
        (29.194, 3.465, 1.618),
        (-40.669, 0.079, None),
        (27.739, 5.591, 1.56873),
        (-14.928, 1.181, 1.834),
        (102.907, d20, None),  # 20
        (24.467, 2.362, 1.5817),
        (-59.882, 0.354, None),
        (-59.882, 1.575, 1.7545),
        (-27.635, 2.756, None),
        (-86.973, 1.488, 1.745),  # 25
        (34.087, d26, None),  # 26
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
