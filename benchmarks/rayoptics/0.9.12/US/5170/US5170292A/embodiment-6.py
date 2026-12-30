"""Zoom lens, 14 elements, 28.65 to 102 mm, f/4.65 to 7.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15, d25, d29
    1: (3.115, 9.133, 14.66, 10.684205),
    2: (10.595, 7.084, 5.645, 39.304011),
    3: (20.135, 4.946, 0.005, 85.200054),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 8.0884e-07, 3.9895e-10, 6.3256e-12, -1.4867e-14),
    11: (0.0, -5.7668e-07, 6.2593e-09, 7.3608e-11, -3.0724e-13),
    28: (0.0, 9.727e-06, -4.0654e-09, -3.2428e-12, -2.1138e-13),
}  # fmt: skip


def rows(d6, d15, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (277.3145, 1.45, 1.834),  # 1
        (33.6428, 8.6961, None),
        (1318.5041, 5.8, 1.67),
        (-160.9367, 3.074, None),
        (50.6574, 8.0469, 1.603),  # 5
        (-51.2298, d6, None),
        (-30.7906, 1.45, 1.83481),
        (24.071, 0.7678, None),
        (31.9068, 4.25, 1.80518),
        (-60.1435, 1.4107, None),  # 10
        (-52.3708, 1.7, 1.83481),
        (-50.6366, 3.4578, None),
        (-1960.4425, 2.2, 1.6968),
        (-49.4049, 1.1, None),
        (0.0, d15, None),  # 15
        (-163.9331, 1.25, 1.834),
        (27.127, 0.2015, None),
        (28.3458, 4.85, 1.51728),
        (-19.461, 0.2151, None),
        (237.0372, 3.25, 1.69942),  # 20
        (-38.0706, 1.3243, None),
        (-18.4688, 1.25, 1.7838),
        (-68.7715, 0.8112, None),
        (-754.7782, 4.0, 1.617),
        (-21.2998, d25, None),  # 25
        (-47.1603, 3.55, 1.84666),
        (-22.9476, 1.3024, None),
        (-19.6796, 0.85, 1.726),
        (38.256, d29, None),  # 29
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
