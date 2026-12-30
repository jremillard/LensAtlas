"""Zoom lens, 10 elements, 6.49 to 18.49 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.32  # no value depends on it

POSITIONS = {  # d7, d10, d13, d20, d26
    1: (0.5, 12.24, 5.49, 3.22, 0.561995),
    2: (6.16, 6.58, 3.76, 4.95, 0.561095),
    3: (11.04, 1.7, 1.88, 6.83, 0.53603),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    19: (-0.028742, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 0.0020015, 8.0313e-05, -2.1351e-06, 1.8651e-07),
    21: (6.9717, -0.00038668, 0.00011494, 1.0948e-06, -2.6828e-07),
    22: (0.7941, 0.00030321, 9.8154e-05, -1.5922e-06, -7.0176e-08),
}  # fmt: skip


def rows(d7, d10, d13, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (41.221, 0.6, 1.84666),  # 1
        (9.706, 2.37, None),
        (0.0, 4.82, 1.90366),
        (0.0, 4.82, 1.90366),
        (0.0, 0.2, None),  # 5
        (22.077, 1.86, 1.7725),
        (-22.077, d7, None),
        (-20.437, 0.5, 1.7432),
        (6.493, 1.32, 1.84666),
        (13.734, d10, None),  # 10
        (0.0, 0.85, None),
        (11.316, 0.98, 1.58913),
        (24.118, d13, None),
        (10.005, 2.01, 1.70154),
        (-89.484, 0.2, None),  # 15
        (7.603, 2.81, 1.48749),
        (-12.596, 0.5, 1.84666),
        (8.576, 0.6, None),
        (7.464, 3.24, 1.5247),
        (5.808, d20, None),  # 20
        (-10.214, 2.18, 1.5247),
        (-5.77, 0.2, None),
        (0.0, 1.48, 1.51633),
        (0.0, 0.6, None),
        (0.0, 0.5, 1.51633),  # 25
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
