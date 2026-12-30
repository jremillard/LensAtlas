"""Zoom lens, 7 elements, 7.98 to 22.98 mm, f/1.84 to 3.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (17.81, 6.49, 2.51),
    2: (9.15, 11.36, 1.87),
    3: (1.3, 21.21, 1.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-4.857, 1.9117e-05, -7.9399e-07, 1.25291e-08, 0.0, 0.0),
    2: (-0.331, -4.8301e-05, -1.87391e-06, 9.14916e-08, -2.06253e-09, 1.96883e-11),
    6: (-0.325, -0.000108286, 5.17066e-07, -7.59167e-08, 3.18869e-09, 0.0),
    7: (-18.058, 7.08103e-05, 5.33584e-07, -6.05038e-08, 3.22384e-09, 0.0),
    12: (0.0, 0.000225205, 1.09111e-05, -1.45088e-06, 2.99941e-08, 0.0),
    13: (0.0, -0.000395988, 5.73474e-05, -4.14057e-06, 6.74351e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-20.591, 0.85, 1.7432),  # 1
        (11.203, 1.99, None),
        (22.665, 2.4, 2.0033),
        (-1878.73, d4, None),
        (0.0, 0.0, None),  # 5
        (8.37, 2.8, 1.59201),
        (-38.98, 0.1, None),
        (9.076, 2.4, 1.883),
        (159.652, 0.5, 1.76182),
        (4.77, d10, None),  # 10
        (163.107, 2.3, 1.52542),
        (-13.302, d12, None),
        (47.335, 0.8, 1.52542),
        (157.532, 0.5, None),
        (0.0, 0.74, 1.54771),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),  # 18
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
