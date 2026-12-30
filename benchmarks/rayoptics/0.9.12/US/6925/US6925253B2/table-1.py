"""Zoom lens for a digital still camera, 5.3-15.9 mm, f/2.76-4.85, table 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.27  # no value depends on it

POSITIONS = {  # d6, d14, d16, d18
    1: (17.139, 4.768, 1.4, 2.437374),
    2: (6.924, 9.701, 1.455, 2.419825),
    3: (1.036, 18.306, 1.497, 2.407509),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.527532, -0.00038883, -9.97691e-06, 1.91208e-07, -1.143e-08),
    8: (-0.083655, -0.000146408, -8.93905e-07, -1.30355e-07, 3.91244e-09),
    13: (0.0, -6.85762e-05, -6.24238e-06, 1.67948e-07, 3.2691e-08),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (16.64, 1.1, 1.7725),  # 1
        (5.698, 2.136, None),
        (29.254, 1.06, 1.60602),
        (8.171, 2.102, None),
        (12.952, 2.0, 1.74077),  # 5
        (66.291, d6, None),
        (0.0, 1.0, None),
        (8.269, 2.0, 1.60602),
        (0.0, 1.355, None),
        (9.932, 2.204, 1.6968),  # 10
        (51.28, 0.91, 1.80518),
        (5.653, 1.0, None),
        (16.39, 1.7, 1.60602),
        (-30.168, d14, None),
        (19.235, 1.56, 1.5168),  # 15
        (-152.973, d16, None),
        (0.0, 2.26, 1.5168),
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
