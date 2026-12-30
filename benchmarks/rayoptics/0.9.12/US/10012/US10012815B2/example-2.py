"""Projection zoom lens, 16 elements, 17.07 to 22.18 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.85  # no value depends on it

POSITIONS = {  # d6, d8, d11, d13, d15, d16, d19, d22, d27
    1: (12.086, 4.402, 70.017, 4.662, 13.959, 12.125, 2.0, 3.226, 2.962),
    2: (12.086, 4.402, 52.272, 10.552, 20.722, 7.871, 2.0, 4.055, 11.479),
    3: (12.086, 4.402, 33.214, 20.951, 26.339, 1.5, 5.3, 3.408, 18.239),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 3.0758e-06, -1.3371e-09, 7.7489e-13, -2.6181e-16, 5.6306e-20),
    2: (0.0, -4.3043e-07, -7.5145e-11, 4.6711e-14, 5.4e-17, -1.828e-20),
    3: (0.0, -3.2787e-06, 5.6279e-10, 1.4073e-12, -1.3655e-15, 4.3028e-19),
}  # fmt: skip


def rows(d6, d8, d11, d13, d15, d16, d19, d22, d27):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (246.1596, 4.5, 1.51633),  # 1
        (83.6007, 14.0, None),
        (59.9509, 2.6, 1.713),
        (27.8248, 15.0, None),
        (-52.6424, 2.0, 1.497),  # 5
        (47.3397, d6, None),
        (-107.4611, 2.0, 1.744),
        (204.022, d8, None),
        (98.0378, 2.3, 1.92286),
        (56.2035, 11.2, 1.673),  # 10
        (-51.832, d11, None),
        (73.4648, 3.3, 1.58913),
        (128.667, d13, None),
        (71.7142, 3.6, 1.80518),
        (1187.446, d15, None),  # 15
        (0.0, d16, None),
        (435.2147, 3.7, 1.51633),
        (-40.3754, 1.3, 1.90366),
        (-66.7994, d19, None),
        (-196.5375, 1.2, 1.90366),  # 20
        (29.1918, 5.9, 1.51633),
        (-44.7197, d22, None),
        (-25.4053, 1.3, 1.90366),
        (76.0061, 5.75, 1.51633),
        (-44.9881, 1.16, None),  # 25
        (261.3289, 8.75, 1.497),
        (-29.8326, d27, None),
        (86.3781, 5.0, 1.80809),
        (-247.1264, 5.0, None),
        (0.0, 37.0, 1.51633),  # 30
        (0.0, 4.0, None),
        (0.0, 19.5, 1.80518),
        (0.0, 6.96, None),  # 33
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
