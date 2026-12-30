"""Zoom lens, 10 elements, 28.79 to 101.62 mm, f/4.33 to 9.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d11, d13, d19
    1: (9.5, 3.14, 2.89, 7.8, 5.989184),
    2: (7.39, 5.68, 4.94, 1.85, 27.22054),
    3: (1.23, 7.07, 6.92, 1.05, 56.3991),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.4532, -1.965e-05, 6.603e-09, -6.817e-10),
    10: (4.209, -5.143e-05, 2.654e-08, -8.482e-09),
    13: (-2.834, -8.895e-05, 2.645e-07, -6.889e-10),
}  # fmt: skip


def rows(d4, d8, d11, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (46.92, 2.4, 1.84665),  # 1
        (696.28, 1.2, None),
        (-47.73, 1.2, 1.6779),
        (20.89, d4, None),
        (15.63, 1.8, 1.80609),  # 5
        (17.84, 3.5, 1.58913),
        (-18.1, 1.0, 1.84665),
        (-35.34, d8, None),
        (0.0, 2.0, None),
        (-19.57, 1.2, 1.80518),  # 10
        (-116.9, d11, None),
        (176.03, 4.9, 1.73077),
        (-14.46, d13, None),
        (-74.45, 1.2, 1.77249),
        (45.43, 2.53, None),  # 15
        (58.77, 2.5, 1.69894),
        (215.43, 3.6, None),
        (-30.22, 1.5, 1.74319),
        (698.7, d19, None),  # 19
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
