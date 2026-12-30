"""Zoom lens, 20 elements, 1 to 5.84 mm, f/1.68 to 2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.05  # no value depends on it

POSITIONS = {  # d14, d22, d28, d33, d39
    1: (0.29, 9.49, 1.46, 1.87, 0.448994),
    2: (7.36, 2.43, 0.77, 2.55, 0.456662),
    3: (8.71, 1.08, 1.17, 2.16, 0.451606),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (1.36203, -0.00154961, -5.12136e-05, 0.0),
    26: (-4.82085, 0.00107535, 1.96665e-05, -6.81464e-07),
}  # fmt: skip


def rows(d14, d22, d28, d33, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (54.227, 0.94, 1.772499),  # 1
        (9.75, 4.35, None),
        (-53.303, 0.76, 1.638539),
        (20.328, 2.29, None),
        (211.98, 1.9, 1.84666),  # 5
        (-20.32, 4.31, None),
        (19.94, 2.83, 1.603112),
        (-19.94, 0.88, None),
        (-938.652, 0.58, 1.84666),
        (10.223, 0.39, None),  # 10
        (14.337, 1.45, 1.48749),
        (-142.318, 0.06, None),
        (9.842, 1.45, 1.696797),
        (590.969, d14, None),
        (11.796, 0.29, 1.882997),  # 15
        (2.928, 0.96, None),
        (-110.824, 1.4, 1.808095),
        (-4.808, 0.47, 1.84862),
        (6.221, 0.42, None),
        (5.47, 1.02, 1.60342),  # 20
        (-7.007, 0.23, 1.882997),
        (-19.59, d22, None),
        (0.0, 2.44, None),
        (-5.647, 0.23, 1.638539),
        (5.647, 1.14, 1.68329),  # 25
        (-18.563, 2.14, None),
        (77.058, 1.17, 1.496999),
        (-8.491, d28, None),
        (26.207, 0.73, 1.603112),
        (-17.547, 0.06, None),  # 30
        (14.49, 0.29, 1.84666),
        (6.816, 1.58, 1.496999),
        (-13.363, d33, None),
        (15.647, 0.85, 1.48749),
        (-8.463, 0.26, 1.698947),  # 35
        (-32.7, 1.46, None),
        (0.0, 5.84, 1.58913),
        (0.0, 1.1, 1.51633),
        (0.0, d39, None),  # 39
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
