"""Zoom lens, 22 elements, 8.75 to 127 mm, f/1.72 to 2.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.44  # no value depends on it

POSITIONS = {  # d8, d17, d20
    1: (0.7326, 39.0272, 7.5525),
    2: (30.3323, 5.3495, 11.6305),
    3: (39.7802, 3.4605, 4.0715),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -3.8436e-05, 1.4528e-08, -7.3974e-10),
}  # fmt: skip


def rows(d8, d17, d20):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (258.52, 1.9, 1.80518),  # 1
        (75.152, 4.2, None),
        (104.187, 9.8, 1.43875),
        (-231.99, 7.14, None),
        (69.494, 9.6, 1.59319),  # 5
        (-1086.331, 0.1, None),
        (49.052, 7.2, 1.59319),
        (141.789, d8, None),
        (207.24, 0.9, 1.90265),
        (12.285, 5.15, None),  # 10
        (-32.608, 2.4, 1.86074),
        (-19.442, 0.9, 1.7481),
        (34.147, 0.25, 1.49521),
        (34.147, 0.1, None),
        (27.894, 6.3, 1.6175),  # 15
        (-12.097, 1.0, 1.84042),
        (-32.704, d17, None),
        (-25.915, 0.9, 1.80411),
        (46.251, 2.45, 1.86074),
        (-218.445, d20, None),  # 20
        (-64.851, 2.65, 1.4645),
        (-30.855, 0.1, None),
        (63.447, 3.85, 1.4645),
        (-121.631, 0.1, None),
        (55.649, 7.55, 1.4645),  # 25
        (-35.301, 1.7, 1.84042),
        (-81.021, 35.65, None),
        (36.304, 6.4, 1.4645),
        (-55.538, 0.7, None),
        (-78.12, 1.5, 1.86994),  # 30
        (27.413, 7.2, 1.4645),
        (-52.585, 0.1, None),
        (204.963, 5.3, 1.51454),
        (-27.126, 1.5, 1.86994),
        (-81.659, 0.1, None),  # 35
        (29.462, 4.6, 1.4645),
        (-957.377, 10.0, None),
        (0.0, 30.0, 1.60342),
        (0.0, 16.2, 1.5168),
        (0.0, 1.32, None),  # 40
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
