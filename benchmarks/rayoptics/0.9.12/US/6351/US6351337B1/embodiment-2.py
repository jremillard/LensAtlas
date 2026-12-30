"""Zoom lens, 6 elements, 6.91 to 17.27 mm, f/3.21 to 4.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.35  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (17.55, 3.06, 2.0, 3.865767),
    2: (2.18, 3.06, 9.85, 3.843369),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.06012, 6.58996e-05, -1.20277e-07, -1.95387e-08, 1.71622e-10),
    3: (2.14424, -0.000499897, -2.89848e-06, 1.47534e-08, 5.65755e-12),
    4: (-1.27497, -0.000500231, 2.84148e-07, -3.81961e-08, -2.40974e-10),
    6: (-0.84213, 0.000119717, 4.2955e-07, 2.92038e-09, -9.66526e-11),
    8: (-0.01455, -0.000376672, -2.71478e-07, -9.7309e-11, -7.0919e-11),
    9: (-2.80311, 0.000131626, -1.94544e-06, -5.85132e-09, -1.3602e-10),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (23.413, 2.0, 1.7433),  # 1
        (5.936, 2.49, None),
        (11.059, 2.29, 1.80518),
        (15.241, d4, None),
        (0.0, 1.0, None),  # 5
        (5.914, 1.98, 1.6935),
        (-51.916, 0.15, None),
        (33.038, 2.03, 1.5938),
        (-13.384, 0.29, None),
        (-21.131, 0.7, 1.69894),  # 10
        (4.407, d11, None),
        (10.013, 2.12, 1.51823),
        (-50.945, d13, None),
        (0.0, 3.0, 1.5168),
        (0.0, d15, None),  # 15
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
print(json.dumps(out))
