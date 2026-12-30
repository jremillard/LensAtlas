"""Zoom lens, 8 elements, 28.8 to 82.5 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d11, d17
    1: (0.89, 8.019, 6.0, 41.97621),
    2: (19.038, 4.655, 3.5, 51.34328),
    3: (35.435, 3.0, 1.0, 59.00287),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 5.7239e-08, 0.0, 0.0, 0.0),
    5: (0.0, -2.442e-05, 0.0, 0.0, 0.0),
    7: (0.0, -6.723e-06, -4.7091e-07, -1.0775e-09, 1.1603e-11),
    8: (0.0, 1.0459e-06, 1.4173e-08, 1.135e-10, 5.7606e-13),
    9: (0.0, 3.3383e-05, 8.3366e-08, 5.6963e-10, 1.8951e-14),
    10: (0.0, -2.9986e-05, -1.9254e-07, -1.6833e-09, -3.474e-11),
    12: (0.0, -2.1525e-05, -1.6523e-07, -1.2504e-09, 2.4548e-13),
    13: (0.0, 3.6943e-05, 8.6997e-08, -1.4067e-09, -3.3103e-13),
    14: (0.0, -2.7071e-06, 3.6859e-08, 2.403e-10, 5.5078e-13),
    16: (0.0, -5.4653e-05, -1.4525e-07, -4.4242e-09, 5.5565e-13),
}  # fmt: skip


def rows(d4, d10, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (57.778, 1.7, 1.84666),  # 1
        (40.44, 2.0, None),
        (40.791, 15.0, 1.671),
        (426.085, d4, None),
        (25.827, 2.5, 1.7725),  # 5
        (10.215, 7.0, None),
        (-349.705, 2.0, 1.7725),
        (24.658, 1.6, None),
        (64.525, 2.0, 1.80518),
        (-132.307, d10, None),  # 10
        (0.0, d11, None),
        (13.586, 3.5, 1.5168),
        (110.242, 1.0, None),
        (131.24, 3.5, 1.5168),
        (-20.738, 1.0, None),  # 15
        (41.365, 2.868, 1.84666),
        (18.627, d17, None),  # 17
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
