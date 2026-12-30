"""Zoom lens, 12 elements, 24 to 45 mm, f/4.18 to 5.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d21, d25
    1: (4.52, 6.39, 14.0, 6.633067),
    2: (12.0, 5.84, 7.36, 19.346903),
    3: (21.54, 3.58, 2.01, 37.501827),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 3.4692e-08, 8.283e-10, -1.0559e-11, 8.1596e-15),
    24: (0.0, 6.5257e-06, 2.5092e-09, 6.6515e-12, -2.0944e-13),
}  # fmt: skip


def rows(d4, d11, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (121.798, 1.6, 1.834),  # 1
        (26.137, 14.5, None),
        (41.949, 7.68, 1.603),
        (-57.027, d4, None),
        (-48.488, 1.4, 1.83481),  # 5
        (20.671, 0.85, None),
        (27.493, 3.85, 1.80518),
        (-68.388, 6.167, None),
        (29.294, 2.15, 1.6968),
        (62.017, 1.1, None),  # 10
        (0.0, d11, None),
        (-254.813, 1.25, 1.834),
        (27.513, 0.2, None),
        (30.527, 4.85, 1.51728),
        (-22.511, 0.2, None),  # 15
        (96.238, 3.25, 1.804),
        (-30.954, 1.38, None),
        (-19.483, 1.25, 1.7847),
        (286.545, 0.35, None),
        (210.745, 4.0, 1.618),  # 20
        (-22.361, d21, None),
        (-36.926, 3.55, 1.84666),
        (-20.731, 2.729, None),
        (-17.605, 1.55, 1.788),
        (112.513, d25, None),  # 25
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
