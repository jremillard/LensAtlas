"""Zoom lens, 7 elements, 1 to 5.55 mm, f/1.8 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d11, d17
    1: (0.21, 1.81, 1.31, 1.000962),
    2: (1.95, 0.75, 1.01, 1.297429),
    3: (2.97, 0.13, 1.35, 0.960457),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.003998, -0.0006729, -0.0003751),
    4: (0.0, 0.00439, -0.0006121, -0.0001113),
    6: (0.0, -0.4179, 0.1636, -2.229),
    10: (0.0, -0.03262, -0.002253, -0.004352),
    15: (0.0, 0.02254, -0.01402, -0.0266),
}  # fmt: skip


def rows(d4, d8, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (6.472, 0.139, 1.78472),  # 1
        (3.187, 0.107, None),
        (2.382, 0.731, 1.60311),
        (-7.852, d4, None),
        (-2.548, 0.086, 1.7432),  # 5
        (0.726, 0.313, None),
        (1.69, 0.247, 1.80518),
        (5.147, d8, None),
        (0.0, 0.13, None),
        (2.207, 0.301, 1.60311),  # 10
        (-9.711, d11, None),
        (2.283, 0.086, 1.84666),
        (1.121, 0.016, None),
        (1.175, 0.462, 1.60311),
        (-2.394, 0.537, None),  # 15
        (0.0, 0.645, 1.51633),
        (0.0, d17, None),  # 17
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
