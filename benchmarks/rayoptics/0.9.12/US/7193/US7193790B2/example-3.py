"""Zoom lens, 9 elements, 5.6 to 26.45 mm, f/2.88 to 4.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.28  # no value depends on it

POSITIONS = {  # d3, d9, d15, d21
    1: (0.4, 13.7, 5.04, 1.16412),
    2: (12.58, 1.48, 9.83, 4.183222),
    3: (14.18, 0.6, 13.92, 3.658772),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.40372, -0.000268674, -4.63426e-06, 1.69402e-07, 1.36982e-07),
    12: (0.0, 0.000431807, -4.69007e-06, 2.12783e-06, 0.0),
    16: (0.0, 3.12388e-06, 9.58565e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (30.161, 0.8, 1.84666),  # 1
        (22.737, 2.8, 1.696797),
        (-249.556, d3, None),
        (51.379, 0.65, 1.882997),
        (6.277, 2.56, None),  # 5
        (-37.365, 0.6, 1.701536),
        (28.813, 0.6, None),
        (11.843, 1.7, 1.92286),
        (30.792, d9, None),
        (0.0, -0.3, None),  # 10
        (7.584, 2.3, 1.583126),
        (-16.263, 0.1, None),
        (4.396, 1.7, 1.48749),
        (11.882, 1.1, 1.84666),
        (3.381, d15, None),  # 15
        (10.627, 2.0, 1.7433),
        (277.104, 1.38, None),
        (0.0, 0.36, 1.51633),
        (0.0, 0.36, None),
        (0.0, 0.58, 1.51633),  # 20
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
print(json.dumps(out))
