"""Zoom lens, 8 elements, 39.1 to 87.3 mm, f/4.12 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d16, d20
    1: (1.5, 8.5, 23.869, 7.739697),
    2: (17.5, 6.065, 10.875, 38.16983),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -9.5844e-07, 4.35e-09, -7.593e-11, 4.0266e-13, -8.8228e-16),
    5: (0.0, 1.5591e-05, 4.6875e-08, -9.357e-12, -8.5301e-13, -2.7882e-15),
    8: (0.0, 3.0441e-05, 5.8747e-08, 2.3924e-09, -1.2474e-11, -2.9758e-14),
    15: (0.0, 7.3939e-06, 4.5904e-07, -1.6826e-08, 2.3028e-10, -3.003e-14),
    17: (0.0, 4.9253e-06, -1.0596e-07, 4.3371e-09, -2.2541e-11, -1.1971e-14),
    18: (0.0, -1.8625e-05, -1.1558e-07, 1.9965e-09, 7.0729e-12, -1.2821e-13),
}  # fmt: skip


def rows(d4, d8, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (31.822, 2.0, 1.84666),  # 1
        (24.038, 0.5, None),
        (27.548, 5.0, 1.5168),
        (714.291, d4, None),
        (-53.899, 1.6, 1.807),  # 5
        (13.245, 0.5, None),
        (13.812, 4.6, 1.78472),
        (111.088, d8, None),
        (0.0, 11.0, 1.5168),
        (0.0, 0.2, None),  # 10
        (0.0, 0.5, None),
        (22.991, 1.735, 1.84666),
        (14.003, 0.3, None),
        (14.451, 4.7, 1.51728),
        (-21.067, 0.2, None),  # 15
        (0.0, d16, None),
        (-80.435, 4.4, 1.84666),
        (-25.446, 3.3, None),
        (-14.082, 1.302, 1.744),
        (119.136, d20, None),  # 20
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
