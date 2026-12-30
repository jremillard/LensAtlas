"""Zoom lens, 7 elements, 8.04 to 23.24 mm, f/1.84 to 3.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (15.41, 4.35, 1.2, 2.8),
    2: (5.04, 7.69, 4.08, 1.05),
    3: (0.74, 18.75, 1.83, 0.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -0.000169022, 3.81608e-06, -2.61953e-08, -2.43105e-12, 3.79084e-14),
    2: (-1.444, -0.000193476, 4.60911e-06, -4.34788e-08, 6.66389e-10, -8.53759e-12),
    6: (-0.075, -0.00020826, 1.8785e-06, -2.92497e-07, 1.16787e-08, 0.0),
    7: (0.0, 0.00011803, -9.91336e-08, -1.33341e-07, 1.03182e-08, 0.0),
    12: (0.0, -0.000102018, 6.11413e-06, -1.60498e-07, 3.08977e-10, 0.0),
    13: (0.0, 0.00134327, -2.38101e-05, 3.14569e-06, -8.47907e-08, 0.0),
    14: (0.0, 0.00289973, -0.000111093, 7.73839e-06, -1.66208e-07, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-29.489, 0.85, 1.7725),  # 1
        (11.494, 0.87, None),
        (20.115, 2.0, 2.0033),
        (244.527, d4, None),
        (0.0, 0.95, None),  # 5
        (8.02, 2.47, 1.58233),
        (-40.089, 0.15, None),
        (9.274, 2.8, 1.883),
        (-3028.174, 0.5, 1.78472),
        (4.809, d10, None),  # 10
        (22.283, 1.68, 1.7433),
        (-65.895, d12, None),
        (-24.255, 1.0, 1.52542),
        (-14.133, d14, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.44, None),  # 18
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
