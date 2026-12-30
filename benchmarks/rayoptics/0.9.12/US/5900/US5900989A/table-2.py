"""Zoom projection lens for a pixel panel, 542.999 to 706.65 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d6, d10, d13
    1: (5200.63, 115.081, 56.378, -37.017, 9.999),
    2: (13225.3, 111.879, 56.378, -74.519, 9.992),
    3: (3769.4, 116.995, 56.378, -9.88, 9.995),
    4: (5185.62, 115.081, 46.0, -4.75, 10.009),
    5: (5239.96, 115.081, 75.0, -88.0, 10.093),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.5457e-08, 3.056e-12, -3.7466e-16, 1.1699e-20, 2.0202e-24, -1.0151e-28),
    2: (0.0, 2.4531e-08, 9.8359e-12, -1.979e-15, 2.645e-19, -1.5527e-23, 3.4627e-28),
    9: (0.0, 4.3896e-08, -6.3309e-11, 9.1509e-14, -6.5759e-17, 2.3749e-20, -3.388e-24),
    13: (-1.0, -2.9975e-09, 1.163e-14, -2.8304e-20, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d6, d10, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (134.9605, 45.0, 1.49176),  # 1
        (348.1941, 8.62976, None),
        (230.1574, 13.0, 1.80518),
        (136.5336, d4, None),
        (521.2834, 23.0, 1.48749),  # 5
        (-217.2857, d6, None),
        (-401.1839, 11.0, 1.53172),
        (-185.1807, 27.793, None),
        (-128.3218, 8.0, 1.49176),
        (2115.1861, d10, None),  # 10
        (0.0, 321.37, None),
        (0.0, 2.0, 1.49176),
        (-145.176, d13, None),  # 13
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
print(json.dumps(out))
