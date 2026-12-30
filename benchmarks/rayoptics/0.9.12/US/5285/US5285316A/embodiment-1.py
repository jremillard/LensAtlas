"""Zoom lens, 11 elements, 5.607 to 42.748 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d10, d11, d13, d19, d21
    1: (0.5, 8.2, 5.3, 7.5, 0.0, 6.029519),
    2: (3.5, 6.4, 4.1, 6.34, 1.16, 6.028466),
    3: (6.5, 4.6, 2.9, 5.03, 2.47, 6.033399),
    4: (8.5, 3.4, 2.1, 4.32, 3.18, 6.037236),
    5: (10.5, 2.2, 1.3, 4.54, 2.96, 6.041755),
    6: (12.5, 1.0, 0.5, 7.5, 0.0, 6.039345),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.7312, -4.3416e-05, -1.6484e-06, 7.2691e-09),
    14: (-2.7195, 6.334e-06, 2.8422e-08, 3.061e-12),
}  # fmt: skip


def rows(d5, d10, d11, d13, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (41.171, 1.1, 1.81264),  # 1
        (20.542, 5.41, 1.59143),
        (-70.255, 0.2, None),
        (15.311, 3.21, 1.59143),
        (38.612, d5, None),  # 5
        (71.425, 0.72, 1.83929),
        (6.967, 2.5, None),
        (-8.213, 0.72, 1.7762),
        (8.0, 1.76, 1.85504),
        (-92.558, d10, None),  # 10
        (0.0, d11, None),
        (13.647406, 2.5, 1.59143),
        (-181.777, d13, None),
        (11.984229, 3.0, 1.59143),
        (-23.283, 0.5, None),  # 15
        (48.416, 0.72, 1.81264),
        (8.424, 0.48, None),
        (10.069, 2.9, 1.59143),
        (-37.886, d19, None),
        (0.0, 6.4, 1.51825),  # 20
        (0.0, d21, None),  # 21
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
print(json.dumps(out))
