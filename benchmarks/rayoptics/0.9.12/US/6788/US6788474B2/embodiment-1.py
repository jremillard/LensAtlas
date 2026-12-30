"""Zoom lens, 12 elements, 5.864 to 58.871 mm, f/2.8 to 3.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d20, d23
    1: (0.8, 20.94, 4.74, 3.75, 6.6, 0.002769747),
    2: (10.91, 10.77, 1.29, 5.42, 8.43, 0.007147311),
    3: (19.99, 2.2, 0.8, 11.17, 2.86, 0.01572851),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (1.416, -0.000102903, -4.90876e-07, -3.41834e-08),
    19: (0.489, -0.000455746, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d10, d11, d16, d20, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (59.315, 1.42, 1.84666),  # 1
        (27.477, 6.07, 1.6779),
        (-4021.223, 0.1, None),
        (24.395, 3.71, 1.72916),
        (67.21, d5, None),  # 5
        (60.579, 0.95, 1.8061),
        (7.551, 4.92, None),
        (-27.873, 0.85, 1.51633),
        (9.394, 2.97, 1.84666),
        (30.69, d10, None),  # 10
        (0.0, d11, None),
        (13.716, 3.24, 1.6935),
        (-220.124, 0.1, None),
        (6.966, 2.0, 1.72342),
        (24.874, 0.85, 1.84666),  # 15
        (5.372, d16, None),
        (-28.096, 1.0, 1.80518),
        (105.63, 0.1, None),
        (9.7, 3.11, 1.58913),
        (-13.116, d20, None),  # 20
        (0.0, 3.5, 1.51633),
        (0.0, 1.0, None),
        (0.0, d23, None),  # 23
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
