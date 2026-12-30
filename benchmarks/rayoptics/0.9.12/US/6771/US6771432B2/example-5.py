"""Zoom lens, 8 elements, 6.027 to 17.996 mm, f/2.62 to 4.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.3  # no value depends on it

POSITIONS = {  # d6, d9, d10, d15, d17
    1: (0.80042, 13.67313, 7.94928, 1.69392, 3.50041),
    2: (6.82411, 7.63416, 4.1863, 6.18157, 2.76626),
    3: (13.07966, 1.39413, 1.19879, 10.4493, 1.49565),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -4.8339e-05, 1.9771e-07, -1.3364e-08),
    11: (0.0, -0.00029041, 2.3089e-05, -1.0828e-06),
    12: (0.0, -0.00019946, 3.1348e-05, -1.4447e-06),
    16: (0.0, -0.00024256, -6.3914e-06, 1.6763e-07),
}  # fmt: skip


def rows(d6, d9, d10, d15, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (37.5126, 1.0, 1.7847),  # 1
        (9.9406, 2.8, None),
        (0.0, 12.0, 1.8061),
        (0.0, 0.3, None),
        (33.853, 3.1, 1.7725),  # 5
        (-21.7247, d6, None),
        (-22.9665, 0.9, 1.7725),
        (7.9115, 2.5, 1.71736),
        (55.6404, d9, None),
        (0.0, d10, None),  # 10
        (8.1626, 2.2, 1.7432),
        (-278.0091, 0.15, None),
        (7.0366, 2.5, 1.60311),
        (50.0, 0.7, 1.84666),
        (4.2115, d15, None),  # 15
        (6.7994, 2.0, 1.58313),
        (13.6965, d17, None),
        (0.0, 1.5, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),  # 20
        (0.0, 1.3586, None),  # 21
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
