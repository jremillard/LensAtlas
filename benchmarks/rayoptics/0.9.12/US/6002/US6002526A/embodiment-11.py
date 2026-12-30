"""Zoom lens, 8 elements, 39.1 to 178 mm, f/4.12 to 9.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8, d16, d20
    1: (0.5, 2.742, 8.6, 23.562, 7.181511),
    2: (0.35, 18.742, 6.588, 10.932, 36.82653),
    3: (0.3, 37.742, 2.643, 2.5, 71.210945),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -4.1997e-07, -4.2211e-09, 3.9331e-11, -2.165e-13, 3.5858e-16),
    5: (0.0, 2.0297e-05, 5.5042e-08, 4.7109e-12, -1.2667e-12, -2.7882e-15),
    8: (0.0, 3.2154e-05, 1.0919e-07, 2.348e-09, -1.2936e-11, -4.394e-14),
    15: (0.0, 9.7282e-06, 4.9559e-07, -1.6909e-08, 2.2867e-10, -4.0309e-14),
    17: (0.0, 1.1634e-06, -8.6594e-08, 4.6093e-09, -2.4384e-11, -3.5299e-15),
    18: (0.0, -1.9011e-05, -1.4546e-07, 2.544e-09, 6.8368e-12, -1.2457e-13),
}  # fmt: skip


def rows(d2, d4, d8, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (32.2, 1.8, 1.84666),  # 1
        (24.809, d2, None),
        (27.548, 5.0, 1.5168),
        (423.969, d4, None),
        (-52.344, 1.4, 1.807),  # 5
        (13.245, 0.5, None),
        (13.812, 4.6, 1.78472),
        (124.418, d8, None),
        (0.0, 11.0, 1.5168),
        (0.0, 0.4, None),  # 10
        (0.0, 0.7, None),
        (23.2, 1.735, 1.84666),
        (14.228, 0.3, None),
        (14.509, 4.7, 1.51728),
        (-21.167, 0.2, None),  # 15
        (0.0, d16, None),
        (-53.948, 4.3, 1.84666),
        (-24.109, 3.3, None),
        (-14.105, 1.302, 1.744),
        (227.438, d20, None),  # 20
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
