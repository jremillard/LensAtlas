"""Zoom lens, 14 elements, 1 to 10.933 mm, f/1.85 to 3.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d25
    1: (0.133, 3.889, 1.037, 0.172, 0.154801),
    2: (2.991, 1.031, 0.301, 0.907, 0.154825),
    3: (3.788, 0.234, 0.923, 0.283, 0.157254),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 0.001888, 0.01104, 0.0),
    12: (0.0, -0.01458, -0.001071, -0.003092),
    13: (0.0, -0.0002996, -5.51e-05, -0.003283),
    16: (0.0, 0.01074, -0.002967, 0.0),
    20: (0.0, -0.004171, -0.00222, 0.003283),
    21: (0.0, -0.02057, -0.004921, 0.003972),
}  # fmt: skip


def rows(d5, d10, d13, d16, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (23.585, 0.172, 1.847),  # 1
        (4.856, 0.61, 1.697),
        (-23.38, 0.029, None),
        (4.561, 0.377, 1.883),
        (14.638, d5, None),  # 5
        (14.638, 0.114, 1.851),
        (1.537, 0.406, None),
        (-1.854, 0.146, 1.806),
        (1.704, 0.311, 1.923),
        (-13.905, d10, None),  # 10
        (0.0, 0.301, None),
        (3.408, 0.414, 1.583),
        (-5.987, d13, None),
        (2.863, 0.095, 1.923),
        (1.789, 0.48, 1.592),  # 15
        (-4.207, d16, None),
        (-8.443, 0.256, 1.946),
        (-1.874, 0.095, 1.847),
        (15.052, 0.133, 1.851),
        (2.768, 0.381, None),  # 20
        (12.657, 0.53, 1.694),
        (-1.746, 0.105, 1.847),
        (-2.481, 1.732, None),
        (0.0, 0.313, 1.517),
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
