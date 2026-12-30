"""Zoom lens, 7 elements, 8.11 to 23.38 mm, f/2.84 to 5.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.41  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (17.017, 6.608, 3.367, 1.35367),
    2: (7.201, 13.158, 2.597, 1.31811),
    3: (1.22, 22.63, 1.6, 1.29251),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.90135e-05, -8.28844e-07, 4.75428e-08, -4.62761e-10),
    4: (0.0, -0.000182056, -3.65764e-06, 1.11552e-07, -1.99236e-09),
    8: (0.0, -0.000369117, -1.51621e-07, -7.13651e-07, 1.89645e-08),
    9: (0.0, 9.8586e-05, 6.97875e-06, -1.19062e-06, 4.96804e-08),
    13: (0.0, 3.73094e-05, -5.60406e-06, 9.99786e-09, 1.94835e-09),
    14: (0.0, 0.000264375, -1.58033e-05, 3.02607e-07, -1.30693e-09),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (354.049, 1.0, 1.7859),  # 1
        (33.114, 1.25, None),
        (39.66, 1.12, 1.80611),
        (7.875, 1.62, None),
        (12.009, 2.105, 1.80518),  # 5
        (47.636, d6, None),
        (0.0, 0.7, None),
        (6.629, 1.904, 1.6935),
        (-56.284, 0.1, None),
        (13.13, 1.8, 1.835),  # 10
        (-17.27, 0.45, 1.71736),
        (4.436, d12, None),
        (24.017, 2.0, 1.58313),
        (-24.458, d14, None),
        (0.0, 0.44, 1.44524),  # 15
        (0.0, 0.9, None),
        (0.0, 0.5, 1.56883),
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
