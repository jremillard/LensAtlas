"""Zoom lens, 12 elements, 1 to 8 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d15, d25
    1: (0.17, 5.29, 2.25, 0.238422),
    2: (3.19, 2.27, 1.93, 0.557798),
    3: (5.2, 0.25, 2.25, 0.244182),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-0.4801, 0.001002, -0.0009996, -0.000109, 0.0001947),
}  # fmt: skip


def rows(d5, d11, d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (9.76, 0.305, 1.80518),  # 1
        (5.255, 0.915, 1.60311),
        (57.424, 0.033, None),
        (5.401, 0.559, 1.6968),
        (14.08, d5, None),  # 5
        (6.644, 0.152, 1.883),
        (1.421, 0.593, None),
        (-7.409, 0.135, 1.6968),
        (3.188, 0.169, None),
        (2.673, 0.423, 1.84666),  # 10
        (19.594, d11, None),
        (0.0, 0.254, None),
        (16.349, 0.152, 1.804),
        (1.863, 0.644, 1.60342),
        (-5.937, d15, None),  # 15
        (-90.322, 0.423, 1.48749),
        (-4.286, 0.025, None),
        (8.585, 0.169, 1.80518),
        (2.706, 0.576, 1.48749),
        (-19.124, 0.025, None),  # 20
        (3.892, 0.542, 1.48749),
        (-5.134, 0.678, None),
        (0.0, 0.423, 1.51633),
        (0.0, 3.389, 1.60342),
        (0.0, d25, None),  # 25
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
