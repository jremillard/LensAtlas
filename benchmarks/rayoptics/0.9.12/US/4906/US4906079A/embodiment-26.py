"""Zoom lens, 10 elements, 12.51 to 62.542 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.63  # no value depends on it

POSITIONS = {  # d5, d9, d11, d27
    1: (1.0, 1.0, 42.654, 1.893684),
    2: (24.422, 7.141, 13.091, 1.925483),
    3: (40.854, 0.8, 3.0, 1.890861),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, 6.5593e-06, 6.142e-08, 1.6792e-10, -7.3747e-12),
}  # fmt: skip


def rows(d5, d9, d11, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (107.9237, 2.2, 1.80518),  # 1
        (58.0932, 11.5, 1.60311),
        (-210.5191, 0.15, None),
        (50.512, 4.0, 1.6968),
        (78.9778, d5, None),  # 5
        (43.9146, 1.0, 1.7725),
        (19.0917, 6.0, None),
        (-28.6378, 1.0, 1.6968),
        (64.7065, d9, None),
        (41.5028, 2.2, 1.84666),  # 10
        (147.4678, d11, None),
        (0.0, 10.0, None),
        (24.0942, 3.0, 1.7725),
        (46.1095, 17.8082, None),
        (662.2276, 3.7, 1.7859),  # 15
        (-52.2952, 0.15, None),
        (40.7902, 6.0, 1.6516),
        (-17.3469, 1.2, 1.80518),
        (-84.4448, 2.0, None),
        (0.0, 9.8, 1.51633),  # 20
        (0.0, 7.35, 1.54771),
        (0.0, 1.0, 1.51633),
        (0.0, 0.3, None),
        (0.0, 6.2, 1.60311),
        (0.0, 0.9, None),  # 25
        (0.0, 1.7, 1.51633),
        (0.0, d27, None),  # 27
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
