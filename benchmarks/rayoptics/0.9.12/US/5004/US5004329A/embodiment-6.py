"""Zoom lens, 12 elements, 36.2 to 101.3 mm, f/4.65 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d22
    1: (1.8, 11.163, 6.862927),
    2: (9.824, 5.056, 22.309592),
    3: (13.293, 0.8, 49.719556),
}

ASPHERES = {  # surface: K, A4, A6
    15: (-1.6914, -3.1449e-05, -1.3227e-07),
    21: (0.3581, 3.0957e-05, 4.3586e-08),
    22: (17.6572, 6.1244e-07, -7.6275e-09),
}  # fmt: skip


def rows(d5, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (31.5189, 1.0, 1.85026),  # 1
        (17.3945, 3.0, 1.6516),
        (24.6805, 0.15, None),
        (17.0385, 3.0, 1.60311),
        (52.159, d5, None),  # 5
        (-16.4636, 0.8, 1.7725),
        (32.5713, 0.8724, None),
        (43.1827, 2.2, 1.84666),
        (-25.3797, 1.0, None),
        (0.0, 1.0, None),  # 10
        (32.4446, 2.4, 1.60311),
        (-27.7269, 0.4699, None),
        (-17.7748, 0.8, 1.78472),
        (31.4495, 3.2, 1.60311),
        (-12.5572, d15, None),  # 15
        (-68.6352, 4.2, 1.80518),
        (-18.5557, 1.0, 1.7725),
        (-34.4687, 0.2, None),
        (-66.0655, 1.0, 1.7725),
        (78.8914, 4.6, None),  # 20
        (-16.9865, 1.2, 1.7725),
        (-79.2636, d22, None),  # 22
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
