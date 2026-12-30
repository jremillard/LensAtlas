"""Zoom lens, 7 elements, 8.21 to 23.63 mm, f/2.81 to 4.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (20.081, 8.267, 2.941, 1.410277),
    2: (7.262, 17.103, 2.31, 1.410956),
    3: (2.46, 25.583, 2.003, 1.414149),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.600402, -4.19472e-05, 2.69824e-07, -2.16852e-08, 1.36418e-10),
    6: (-3.536689, -3.34452e-05, -5.55785e-06, -1.43368e-07, 2.31754e-09),
    12: (84.603002, 9.73303e-05, -1.70802e-06, 5.1434e-08, 1.32618e-09),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (199.2, 1.5, 1.8043),  # 1
        (7.015, 2.37, None),
        (12.76, 2.35, 1.847),
        (45.132, d4, None),
        (0.0, 0.6, None),  # 5
        (10.455, 3.4, 1.5145),
        (-19.21, 0.44, None),
        (13.5, 2.4, 1.835),
        (-7.18, 0.6, 1.6727),
        (5.53, d10, None),  # 10
        (20.04, 2.55, 1.5145),
        (-54.5, d12, None),
        (0.0, 3.0, 1.5168),
        (0.0, d14, None),  # 14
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
