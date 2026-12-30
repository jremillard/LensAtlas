"""Zoom lens, 7 elements, 1 to 5.56 mm, f/1.8 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d11, d17
    1: (0.22, 1.8, 1.3, 0.94396),
    2: (1.96, 0.74, 0.99, 1.24787),
    3: (2.98, 0.12, 1.34, 0.90718),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -0.004342, -0.0008034, -0.0002515),
    4: (0.0, 0.004136, -0.0005524, -5.521e-06),
    6: (0.0, -0.4234, 0.2568, -2.252),
    10: (0.0, -0.04451, 0.001977, -0.009095),
    15: (0.0, 0.02149, -0.01911, -0.0258),
}  # fmt: skip


def rows(d4, d8, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (6.052, 0.139, 1.80518),  # 1
        (3.036, 0.107, None),
        (2.324, 0.731, 1.60311),
        (-7.803, d4, None),
        (-2.491, 0.086, 1.7725),  # 5
        (0.743, 0.307, None),
        (1.815, 0.247, 1.84666),
        (6.787, d8, None),
        (0.0, 0.1, None),
        (2.027, 0.301, 1.51633),  # 10
        (-5.187, d11, None),
        (2.31, 0.086, 1.84666),
        (1.1, 0.016, None),
        (1.154, 0.462, 1.60311),
        (-2.393, 0.537, None),  # 15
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
