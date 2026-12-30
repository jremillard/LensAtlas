"""Zoom projection lens, 9 elements, 9.8 to 14.7 mm, f/1.91 to 2.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.49  # no value depends on it

POSITIONS = {  # d8, d10, d16
    1: (38.4975, 7.151, 2.0),
    2: (20.7515, 8.121, 8.757),
    3: (11.01, 8.87, 14.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.24611e-05, -5.20836e-08, 1.04333e-10, -3.10919e-14, 0.0),
    4: (-0.25, 1.16691e-05, -5.42206e-08, -3.43475e-10, 1.85759e-12, -3.66766e-15),
    14: (0.0, 2.43293e-05, 2.68557e-08, 2.36833e-10, -1.00377e-12, 0.0),
}  # fmt: skip


def rows(d8, d10, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (37.59, 2.5, 1.84666),  # 1
        (21.906, 5.97, None),
        (33.952, 3.5, 1.525),
        (17.367, 13.04, None),
        (-63.934, 1.4, 1.7725),  # 5
        (39.536, 6.97, None),
        (55.456, 5.5, 1.80518),
        (-118.324, d8, None),
        (35.974, 3.14, 1.8061),
        (662.843, d10, None),  # 10
        (0.0, 10.16, None),
        (-24.364, 3.5, 1.84666),
        (53.801, 4.2, 1.58913),
        (-38.784, 2.53, None),
        (180.219, 7.4, 1.497),  # 15
        (-21.179, d16, None),
        (47.236, 4.41, 1.48749),
        (-98.996, 5.0, None),
        (0.0, 27.6, 1.5168),
        (0.0, 3.0, None),  # 20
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
