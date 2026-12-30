"""Zoom lens, 11 elements, 5.1 to 48.9 mm, f/2.2 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d5, d10, d14, d20, d22
    1: (0.5, 13.505, 9.617, 1.0, 3.478771),
    2: (9.086, 4.919, 5.891, 4.726, 3.48117),
    3: (13.505, 0.5, 0.2, 10.417, 3.541198),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00087732, -1.353e-05, 3.1574e-07, 0.0),
    10: (0.0, 0.00058793, -4.7078e-06, -2.5169e-07, 1.8773e-08),
    12: (0.0, -0.00017364, 1.4615e-05, -1.3173e-06, 5.4342e-08),
    14: (0.0, -4.4606e-05, 1.7082e-05, -1.5023e-06, 6.4066e-08),
    19: (0.0, -0.0012211, 1.1329e-05, -1.2342e-07, 0.0),
    20: (0.0, -9.1492e-05, 5.8137e-05, 1.1083e-06, 0.0),
}  # fmt: skip


def rows(d5, d10, d14, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (47.735, 0.8, 1.84666),  # 1
        (23.658, 3.072, 1.59286),
        (-113.204, 0.1, None),
        (16.286, 2.151, 1.4931),
        (52.129, d5, None),  # 5
        (32.852, 0.65, 1.7725),
        (7.245, 2.565, None),
        (-8.386, 0.7, 1.7725),
        (6.514, 1.86, 1.84666),
        (-67.944, d10, None),  # 10
        (0.0, 0.5, None),
        (8.994, 1.803, 1.7049),
        (-757.679, 0.6, 1.84666),
        (16.35, d14, None),
        (6.901, 2.778, 1.48749),  # 15
        (42.197, 0.1, None),
        (7.06, 2.808, 1.48749),
        (-25.612, 0.1, None),
        (68.296, 2.499, 1.84922),
        (6.757, d20, None),  # 20
        (0.0, 3.4, 1.5168),
        (0.0, d22, None),  # 22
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
