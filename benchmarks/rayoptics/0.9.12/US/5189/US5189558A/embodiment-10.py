"""Zoom lens, 9 elements, 6.9 to 38.8 mm, f/1.41 to 1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d19
    1: (0.6, 8.315, 3.459, 4.501, 0.1314534),
    2: (9.406, 3.911, 2.5, 5.459, 0.1326051),
    3: (15.23, 1.0, 5.959, 2.0, 0.1313397),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00040016, -1.7286e-06, -3.7067e-08),
    16: (0.0, -0.00069721, -3.3798e-06, -3.7651e-08),
}  # fmt: skip


def rows(d5, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (43.0767, 1.2, 1.80518),  # 1
        (19.556, 4.2, 1.60311),
        (-600.3543, 0.15, None),
        (20.8028, 3.3, 1.65844),
        (127.7478, d5, None),  # 5
        (40.8164, 0.8, 1.6968),
        (6.1997, 2.3, None),
        (-8.3248, 0.7, 1.60311),
        (8.9835, 2.0, 1.84666),
        (86.3663, d10, None),  # 10
        (0.0, 1.5, None),
        (8.2684, 4.6, 1.58913),
        (-15.6514, 0.15, None),
        (54.7313, 5.0896, 1.84666),
        (7.8285, d15, None),  # 15
        (7.0945, 4.0, 1.48749),
        (-11.6664, d17, None),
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
