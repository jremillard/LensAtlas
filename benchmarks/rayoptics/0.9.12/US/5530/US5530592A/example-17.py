"""Zoom lens, 12 elements, 1 to 12.65 mm, f/1.7 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d16, d21, d26
    1: (0.17, 6.11, 2.75, 0.21, 0.43902),
    2: (3.65, 1.88, 1.71, 1.99, 0.446344),
    3: (5.97, 0.31, 2.75, 0.21, 0.439341),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-1.049, -0.002648, 0.000536, -0.0003779, 4.93e-05),
}  # fmt: skip


def rows(d6, d12, d16, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (21.532, 0.312, 1.84666),  # 1
        (8.061, 0.091, None),
        (9.418, 0.916, 1.6968),
        (-49.597, 0.041, None),
        (6.245, 0.645, 1.6968),  # 5
        (31.447, d6, None),
        (9.27, 0.166, 1.883),
        (1.615, 0.713, None),
        (-2.851, 0.145, 1.6968),
        (4.253, 0.208, None),  # 10
        (4.042, 0.416, 1.84666),
        (-15.249, d12, None),
        (0.0, 0.937, None),
        (5.515, 1.0, 1.60342),
        (-5.139, 0.187, 1.883),  # 15
        (-70.309, d16, None),
        (14.435, 0.479, 1.51633),
        (-6.403, 0.031, None),
        (6.12, 0.187, 1.80518),
        (2.617, 0.937, 1.48749),  # 20
        (-6.615, d21, None),
        (3.194, 0.416, 1.48749),
        (4.564, 0.833, None),
        (0.0, 0.52, 1.51633),
        (0.0, 3.125, 1.60342),  # 25
        (0.0, d26, None),  # 26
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
