"""Zoom lens, 10 elements, 5.944 to 16.941 mm, f/2.681 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d15, d18, d22
    1: (14.572, 2.685, 2.893, 0.819789),
    2: (8.372, 1.388, 10.39, 0.768923),
    3: (2.082, 4.657, 13.411, 0.749048),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 0.0, 0.0, 0.0, -1.68206e-09, -1.56722e-10),
    14: (0.0, 0.000913893, 3.1159e-05, 3.6187e-06, -2.64497e-07, 0.0),
    15: (0.0, 0.00209991, 4.51156e-05, 7.89522e-06, -4.36341e-07, 0.0),
    19: (0.0, -0.000733219, 2.72532e-05, 0.0, 0.0, 0.0),
    20: (0.0, -9.57789e-05, 2.61156e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.7, 1.7725),  # 1
        (5.998, 2.325, None),
        (0.0, 7.16, 1.84666),
        (0.0, 0.1, None),
        (187.663, 0.6, 1.48749),  # 5
        (11.323, 1.457, 1.8061),
        (100.449, d7, None),
        (0.0, 0.1, None),
        (10.946, 1.68, 1.67003),
        (-67.617, 0.1, None),  # 10
        (7.828, 3.344, 1.497),
        (-28.442, 0.786, 1.84666),
        (11.474, 1.536, None),
        (27.094, 1.2, 1.53048),
        (294.585, d15, None),  # 15
        (34.36, 0.703, 1.883),
        (5.622, 1.964, 1.71736),
        (17.636, d18, None),
        (48.043, 2.522, 1.53048),
        (-8.704, 1.166, None),  # 20
        (0.0, 1.1, 1.5168),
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
