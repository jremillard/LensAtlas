"""Zoom lens, 7 elements, 9 to 54 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d9, d10, d14
    1: (2.911, 27.594, 11.966, 25.282843),
    2: (19.091, 11.414, 12.297, 24.951753),
    3: (29.985, 0.52, 18.219, 19.030534),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -0.00020124, -2.1154e-06, 1.4744e-08),
    11: (0.0, -8.1624e-05, 5.1417e-07, 5.1314e-08),
    14: (0.0, 0.00013396, 2.507e-06, -7.6125e-09),
}  # fmt: skip


def rows(d5, d9, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (98.5525, 2.0, 1.80518),  # 1
        (28.7173, 8.4996, 1.60729),
        (-614.9359, 0.1348, None),
        (31.7354, 4.6994, 1.70154),
        (230.7893, d5, None),  # 5
        (-17.5438, 0.9, 1.883),
        (11.2089, 3.594, None),
        (-35.3635, 2.5, 1.84666),
        (-12.99, d9, None),
        (0.0, d10, None),  # 10
        (-15.3941, 0.7, 1.84666),
        (-63.4565, 0.5694, None),
        (15.6213, 5.6, 1.60311),
        (-11.8455, d14, None),  # 14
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
