"""Zoom lens, 7 elements, 3.33 to 9.23 mm, f/2.8 to 4.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d10, d12, d18
    1: (5.03, 0.56, 1.3, 0.4813152),
    2: (2.23, 1.79, 1.87, 0.4776332),
    3: (0.52, 3.74, 2.63, 0.4506985),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0040091, -0.00027928, 1.4177e-05),
    4: (0.0, 0.00034011, -0.0001851, -1.2851e-05),
    6: (0.0, -0.00059142, -7.0142e-05, -2.5056e-05),
    10: (0.0, 0.012471, 0.0013152, 0.00068878),
    12: (0.0, 0.0031795, -0.0015075, 6.1765e-05),
    14: (0.0, 0.0031479, -5.7541e-05, 8.3945e-06),
}  # fmt: skip


def rows(d4, d10, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-5.98, 0.5, 1.6204),  # 1
        (3.25, 0.29, None),
        (4.29, 0.94, 1.7552),
        (13.18, d4, None),
        (0.0, 0.0, None),  # 5
        (3.3, 1.01, 1.6204),
        (-12.57, 0.1, None),
        (4.49, 0.99, 1.6204),
        (-5.35, 0.5, 1.74),
        (4.84, d10, None),  # 10
        (-11.06, 0.5, 1.5174),
        (3.62, d12, None),
        (9.4, 1.54, 1.6779),
        (-4.42, 0.1, None),
        (0.0, 1.44, 1.5477),  # 15
        (0.0, 0.8, None),
        (0.0, 0.6, 1.5163),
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
