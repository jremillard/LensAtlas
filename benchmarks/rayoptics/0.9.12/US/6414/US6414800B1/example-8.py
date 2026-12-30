"""Zoom lens for video cameras, 13 elements, 1 to 7.82 mm, f/2.85 to 2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d12, d20, d27
    1: (0.14, 3.19, 1.44, 0.8364093),
    2: (2.41, 0.92, 0.74, 1.546373),
    3: (3.05, 0.28, 1.11, 1.178348),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-5.44933, 0.03579149, 0.00773545, -0.0791037, 0.0989082),
}  # fmt: skip


def rows(d5, d12, d20, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (7.191, 0.24, 1.84666),  # 1
        (4.108, 1.09, 1.48749),
        (-29.65, 0.03, None),
        (3.612, 0.62, 1.696797),
        (11.629, d5, None),  # 5
        (11.021, 0.14, 1.804),
        (0.994, 0.54, None),
        (-3.274, 0.11, 1.719995),
        (5.236, 0.09, None),
        (2.063, 0.37, 1.84666),  # 10
        (-10.253, 0.1, 1.772499),
        (4.257, d12, None),
        (0.0, 0.26, None),
        (2.296, 0.34, 1.583126),
        (10.31, 0.17, None),  # 15
        (8.535, 0.12, 1.761821),
        (2.545, 0.04, None),
        (3.479, 0.31, 1.518229),
        (-3.479, 0.29, None),
        (0.0, d20, None),  # 20
        (-9.188, 0.28, 1.603112),
        (-3.192, 0.03, None),
        (2.764, 0.5, 1.48749),
        (-2.764, 0.1, 1.84666),
        (-9.694, 0.81, None),  # 25
        (0.0, 0.59, 1.51633),
        (0.0, d27, None),  # 27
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
