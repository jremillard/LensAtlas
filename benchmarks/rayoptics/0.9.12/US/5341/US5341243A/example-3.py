"""Zoom lens, 12 elements, 1 to 7.6 mm, f/1.65 to 2.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d23
    1: (0.18, 2.8, 0.97, 1.217876),
    2: (2.21, 0.78, 0.44, 1.743212),
    3: (2.78, 0.21, 0.97, 1.210465),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.01715, 0.003506, 3.715e-05),
}  # fmt: skip


def rows(d5, d10, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (7.446, 0.138, 1.80518),  # 1
        (3.672, 0.574, 1.51633),
        (-13.78, 0.037, None),
        (3.219, 0.416, 1.60311),
        (11.755, d5, None),  # 5
        (4.976, 0.111, 1.6968),
        (1.101, 0.423, None),
        (-1.492, 0.111, 1.6968),
        (1.442, 0.259, 1.84666),
        (129.653, d10, None),  # 10
        (0.0, 0.2, None),
        (2.25, 0.463, 1.60311),
        (-3.189, 0.064, None),
        (-2.292, 0.111, 1.80518),
        (-6.099, d15, None),  # 15
        (4.707, 0.12, 1.84666),
        (2.436, 0.168, None),
        (17602.765, 0.287, 1.60311),
        (-2.688, 0.027, None),
        (2.698, 0.351, 1.51633),  # 20
        (-5.82, 0.74, None),
        (0.0, 0.74, 1.51633),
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
