"""Zoom lens, 8 elements, 4.33 to 10.28 mm, f/2.75 to 4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (10.38, 1.45, 3.442, 0.999642),
    2: (5.12, 5.6, 2.939, 0.99995),
    3: (1.4, 10.98, 2.873, 1.000352),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.00136732, -6.93407e-05, -7.84082e-07, 2.83825e-07, -5.7812e-08, -7.22128e-10, 4.13152e-10, -1.85992e-11),
    8: (0.0, -0.000408236, -7.60989e-06, 7.45071e-07, -9.85596e-08, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 6.16408e-05, 4.52472e-06, 2.22316e-07, -1.94698e-08, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -0.000241112, 1.88581e-05, -1.48017e-06, 4.92294e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (18.512, 1.0, 1.7725),  # 1
        (6.948, 0.99, None),
        (13.261, 1.0, 1.7433),
        (4.13, 1.63, None),
        (7.992, 1.76, 1.84666),  # 5
        (21.77, d6, None),
        (0.0, 1.0, None),
        (5.666, 3.23, 1.72342),
        (-10.575, 0.8, 1.80518),
        (5.648, 0.31, None),  # 10
        (11.807, 1.7, 1.5168),
        (-11.807, 0.1, None),
        (0.0, 1.34, 1.5168),
        (-15.216, d14, None),
        (11.05, 1.64, 1.48749),  # 15
        (47.539, d16, None),
        (0.0, 3.25, 1.5168),
        (0.0, d18, None),  # 18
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
