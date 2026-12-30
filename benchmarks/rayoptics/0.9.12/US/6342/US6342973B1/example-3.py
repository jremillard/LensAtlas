"""Zoom lens, 10 elements, 3.7995 to 95.672 mm, f/1.65 to 3.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d19
    1: (1.1, 37.5453, 10.8683, 5.6371, 6.498689),
    2: (30.5066, 8.1386, 5.0614, 11.4439, 6.385769),
    3: (36.6956, 1.9496, 12.3798, 4.1255, 6.54709),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -2.23785e-05, -1.1138e-07, -2.49928e-09, 4.19717e-11),
    14: (0.0, -0.000166571, -6.73292e-07, 7.01635e-09, -3.0224e-10),
}  # fmt: skip


def rows(d5, d10, d13, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (65.85, 1.2, 1.84666),  # 1
        (36.0, 5.05, 1.48749),
        (-167.0, 0.2, None),
        (31.7, 3.23, 1.6968),
        (89.0, d5, None),  # 5
        (103.55, 0.74, 1.834),
        (6.3, 2.63, None),
        (-14.36, 0.71, 1.51742),
        (7.991, 2.53, 1.84666),
        (83.85, d10, None),  # 10
        (0.0, 1.4, None),
        (16.49, 2.24, 1.58547),
        (-493.0, d13, None),
        (28.65, 2.45, 1.58547),
        (-13.5, 1.86, 1.84666),  # 15
        (30.0, 3.8, 1.72342),
        (-13.69, d17, None),
        (0.0, 1.2, 1.5168),
        (0.0, d19, None),  # 19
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
