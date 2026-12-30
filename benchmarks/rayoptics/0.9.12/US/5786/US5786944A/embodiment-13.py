"""Zoom lens, 9 elements, 82 to 234 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d18
    1: (9.737, 11.538, 29.103537),
    2: (32.164, 5.884, 46.119802),
    3: (37.729, 1.0, 91.849431),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -5.0885e-05, -3.3844e-07, 5.9822e-09, -6.9159e-11, 3.1293e-13),
    13: (0.0, -0.00011983, 8.3127e-07, -8.4355e-09, 7.0463e-11, -3.1428e-13),
    16: (0.0, -0.00012509, 7.4056e-07, -8.3283e-09, 6.8124e-11, -3.0883e-13),
}  # fmt: skip


def rows(d5, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (43.926, 12.0, 1.6398),  # 1
        (246.738, 2.0, None),
        (31.08, 8.85, 1.48749),
        (278.824, 1.3, 1.78472),
        (29.662, d5, None),  # 5
        (-27.53, 3.0, 1.85),
        (99.569, 0.85, None),
        (0.0, 0.85, None),
        (-98.291, 5.5, 1.51728),
        (-17.029, 0.1, None),  # 10
        (41.613, 4.0, 1.48749),
        (-21.925, d12, None),
        (-108.562, 0.75, 1.805),
        (23.084, 1.95, None),
        (-144.723, 0.75, 1.85),  # 15
        (34.666, 0.23, None),
        (86.655, 2.6, 1.7985),
        (-30.346, d18, None),  # 18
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
