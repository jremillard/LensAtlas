"""Projection lens, 14 elements, 9.7 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.49  # no value depends on it

POSITIONS = {  # d6, d9, d27
    1: (21.13, 20.21, 0.01301606),
    2: (19.44, 21.9, 0.007933049),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-1.2, 0.00017756055, 1.7405304e-05, -5.4892861e-07, 3.114433e-09, 9.8080681e-11, -5.2542194e-13, -1.6522972e-14, -1.0328503e-17, 1.4168236e-18, 8.3890885e-21),
    2: (-4.7978309, 0.00021343861, 8.8824027e-06, -1.0621232e-07, -4.162025e-09, -5.0516375e-11, 4.1947132e-13, 3.1957488e-14, 4.216601e-16, 6.2448618e-18, -3.394075e-19),
    19: (-1.0, 0.0, -8.7553168e-06, -4.4405706e-06, 1.7949489e-07, 3.3102559e-08, -3.2230879e-09, 7.2297331e-11, 2.9107122e-12, 0.0, 0.0),
    20: (-1.0, 0.0, -1.5797861e-07, -3.4704604e-06, 1.6531191e-07, 3.0864841e-09, 1.3610341e-09, -2.0563223e-10, 8.375111e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d9, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-71.436, 7.0, 1.491),  # 1
        (-420.815, 10.0, None),
        (38.526, 2.2, 1.5168),
        (24.244, 7.97, None),
        (169.946, 1.8, 1.80518),  # 5
        (17.916, d6, None),
        (-27.684, 1.5, 1.60311),
        (27.684, 6.0, 1.62004),
        (-38.636, d9, None),
        (40.88, 2.61, 1.80518),  # 10
        (0.0, -1.0, None),
        (0.0, 9.41, None),
        (27.41, 1.2, 1.7725),
        (17.241, 8.95, 1.48749),
        (-22.62, 0.1, None),  # 15
        (-21.854, 1.5, 1.7725),
        (21.854, 9.33, 1.48749),
        (-21.854, 1.79, None),
        (-919.526, 3.2, 1.51007),
        (-208.534, 1.99, None),  # 20
        (-73.905, 1.5, 1.80518),
        (31.974, 6.92, 1.497),
        (-59.48, 0.4, None),
        (50.278, 8.68, 1.497),
        (-33.637, 13.0, None),  # 25
        (0.0, 26.3, 1.5168),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
print(json.dumps(out))
