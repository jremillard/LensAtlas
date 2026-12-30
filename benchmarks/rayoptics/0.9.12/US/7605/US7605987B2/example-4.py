"""Zoom lens, 9 elements, 6.61 to 45.43 mm, f/3.39 to 4.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.51, 15.31, 4.18, 5.02),
    2: (6.16, 7.76, 8.58, 6.11),
    3: (11.11, 0.82, 13.41, 3.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 4.16555e-05, -5.40884e-08, -3.7603e-10, 4.65046e-12, 0.0),
    5: (0.0, 0.00036607, -3.46967e-06, 7.73761e-08, -3.63463e-10, 0.0),
    12: (0.0, -0.000901805, -1.02157e-05, -2.50416e-06, 2.54415e-07, 0.0),
    13: (0.0, 0.000734153, 1.94697e-05, -3.89976e-06, 6.17204e-07, 0.0),
    17: (0.0, 0.000200092, 1.85808e-05, -1.39689e-06, 5.59649e-08, -9.13926e-10),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (35.0, 0.8, 1.94595),  # 1
        (21.519, 0.15, None),
        (15.856, 3.34, 1.6935),
        (-42.74, d4, None),
        (-21.157, 0.9, 1.83481),  # 5
        (32.306, 1.47, None),
        (-12.236, 0.65, 1.883),
        (10.974, 0.32, None),
        (15.031, 1.84, 1.94595),
        (-72.029, d10, None),  # 10
        (0.0, 0.5, None),
        (4.559, 2.45, 1.58313),
        (-21.705, 0.3, None),
        (6.006, 1.0, 1.48749),
        (7.342, 0.45, 2.00069),  # 15
        (3.305, d16, None),
        (18.458, 2.7, 1.52542),
        (-18.78, d18, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 22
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
