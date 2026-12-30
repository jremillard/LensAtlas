"""Zoom lens, 17 elements, 37.54 to 224.77 mm, f/3.96 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d22, d28, d31
    1: (1.4, 22.88, 23.16, 4.24, 46.263595),
    2: (31.82, 12.87, 17.61, 3.82, 62.281699),
    3: (49.3, 1.97, 12.65, 0.92, 81.114363),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.352249, -3.07459e-06, 4.8003e-10, 1.30188e-11),
}  # fmt: skip


def rows(d5, d13, d22, d28, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (102.0, 2.5, 1.84665),  # 1
        (62.64, 10.6, 1.48749),
        (-1069.4, 0.15, None),
        (67.87, 6.9, 1.60311),
        (372.53, d5, None),  # 5
        (44.11, 1.8, 1.804),
        (15.65, 5.83, None),
        (-39.45, 1.7, 1.77249),
        (81.5, 0.2, None),
        (29.14, 3.9, 1.84665),  # 10
        (-49.26, 0.68, None),
        (-30.88, 1.5, 1.88299),
        (135.23, d13, None),
        (0.0, 1.0, None),
        (24.91, 4.8, 1.58312),  # 15
        (-59.43, 0.2, None),
        (54.73, 5.0, 1.51633),
        (-28.26, 1.3, 1.8348),
        (-2714.66, 0.2, None),
        (25.93, 4.0, 1.51633),  # 20
        (-111.53, 1.2, 1.8348),
        (20.31, d22, None),
        (-103252.75, 5.0, 1.804),
        (-32.47, 1.44, None),
        (-26.39, 1.6, 1.84665),  # 25
        (-45.87, 0.2, None),
        (47.51, 6.5, 1.48749),
        (-81.0, d28, None),
        (124.65, 2.0, 1.71299),
        (34.05, 3.0, 1.84665),  # 30
        (39.04, d31, None),  # 31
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
