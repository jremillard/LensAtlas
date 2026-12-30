"""Zoom lens, 8 elements, 10.3 to 26.2 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.52  # no value depends on it

POSITIONS = {  # d4, d8, d10, d22
    1: (1.017, 0.8, 11.304, 1.160389),
    2: (6.709, 2.084, 4.328, 1.16056),
    3: (11.121, 0.8, 1.2, 1.160674),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00034141, -9.2413e-06, -1.3878e-06),
    15: (0.0, 0.00073911, 8.8666e-05, -1.0889e-05),
}  # fmt: skip


def rows(d4, d8, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (17.6881, 0.9, 1.84666),  # 1
        (12.6763, 0.1, None),
        (13.0173, 3.9946, 1.6968),
        (171.4669, d4, None),
        (-104.819, 0.7, 1.6968),  # 5
        (9.5107, 1.3789, None),
        (-27.604, 0.7, 1.617),
        (29.8089, d8, None),
        (21.0985, 1.3747, 1.84666),
        (64.3709, d10, None),  # 10
        (0.0, 0.9, None),
        (4.9976, 3.6797, 1.72),
        (813.6221, 0.042, None),
        (13.1466, 0.7, 1.80518),
        (3.4291, 0.6365, None),  # 15
        (4.7753, 2.1761, 1.6935),
        (10.488, 3.5862, None),
        (0.0, 1.6, 1.51633),
        (0.0, 4.4, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.6, 1.51633),
        (0.0, d22, None),  # 22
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
