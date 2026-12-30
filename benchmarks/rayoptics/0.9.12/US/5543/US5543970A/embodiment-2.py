"""Zoom lens, 7 elements, 9.25 to 52.5 mm, f/1.63 to 2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d17
    1: (27.968, 2.9, 6.1, 5.0, 8.510929),
    2: (13.286, 17.581, 2.649, 8.451, 8.511075),
    3: (1.999, 28.869, 5.348, 5.752, 8.510484),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00019345, -1.4283e-08, -4.5281e-08),
    10: (0.0, -1.3108e-05, -1.346e-07, 2.51e-10),
    14: (0.0, -0.00011599, 2.5408e-07, 1.2845e-10),
}  # fmt: skip


def rows(d4, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (31.353, 1.5, 1.84666),  # 1
        (19.918, 1.4, None),
        (21.437, 5.3, 1.713),
        (-403.794, d4, None),
        (-39.216, 1.1, 1.7725),  # 5
        (8.429, 2.1, None),
        (14.087, 3.0, 1.84666),
        (29.122, d8, None),
        (0.0, d9, None),
        (15.958, 4.2, 1.7725),  # 10
        (-71.528, 5.3, None),
        (-20.112, 2.5, 1.84666),
        (23.352, 1.8, None),
        (22.6, 4.2, 1.713),
        (-15.967, d15, None),  # 15
        (0.0, 5.0, 1.5168),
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
