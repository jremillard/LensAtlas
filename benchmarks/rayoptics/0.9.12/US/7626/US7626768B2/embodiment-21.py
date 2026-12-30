"""Zoom lens, 7 elements, 6.78 to 19.33 mm, f/1.96 to 3.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.34  # no value depends on it

POSITIONS = {  # d6, d12, d14, d18
    1: (11.77, 7.74, 0.8, 0.505353),
    2: (5.18, 10.13, 2.44, 0.496701),
    3: (1.15, 14.95, 4.14, 0.508354),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00120467, -3.77105e-05, 8.31782e-07, -9.81491e-09, 5.46771e-11),
    2: (0.0, 0.001341, -3.05456e-05, -1.6228e-07, 2.33953e-08, -2.23641e-10),
    7: (0.0, -0.000513225, -2.99283e-06, 7.30923e-08, -4.31509e-09, 0.0),
    8: (0.0, 0.00065362, -3.25133e-06, 1.51177e-07, 0.0, 0.0),
    13: (0.0, -0.00203194, -0.000281251, 2.90448e-05, -8.59119e-07, -3.68943e-09),
    14: (0.0, -0.00255278, -0.000149009, 1.67952e-05, -4.93972e-07, 0.0),
}  # fmt: skip


def rows(d6, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (21.346, 1.2, 1.80139),  # 1
        (6.706, 2.92, None),
        (9.22, 1.65, 1.80518),
        (22.664, 1.53, None),
        (-10.558, 0.6, 1.713),  # 5
        (-239.406, d6, None),
        (6.127, 2.64, 1.5924),
        (-17.843, 0.1, None),
        (9.432, 0.6, 1.84666),
        (5.43, 2.72, None),  # 10
        (-21.877, 1.3, 1.497),
        (-7.458, d12, None),
        (-18.253, 0.8, 1.60717),
        (-46.532, d14, None),
        (0.0, 0.64, 1.54892),  # 15
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),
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
