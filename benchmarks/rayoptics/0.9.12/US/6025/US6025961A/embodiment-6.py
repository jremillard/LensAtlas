"""Zoom lens, 5 elements, 7.2 to 20.9 mm, f/3.43 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.36  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (17.682, 3.0, 4.854936),
    2: (8.748, 7.597, 4.857802),
    3: (3.5, 15.42, 4.849219),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.00011342, 9.5012e-07, 3.0259e-08, -7.7644e-10, 7.5944e-12),
    8: (0.0, -0.001152, -2.779e-05, -3.8221e-07, -7.5295e-10, -5.2428e-13),
    9: (0.0, 0.00029172, 3.9502e-05, 3.0055e-07, 5.1411e-10, 9.8641e-13),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (36.213, 1.562, 1.805),  # 1
        (5.697, 2.25, None),
        (7.603, 2.623, 1.80518),
        (10.754, d4, None),
        (0.0, 1.5, None),  # 5
        (4.881, 4.287, 1.48749),
        (-44.215, 0.51, None),
        (-30.927, 2.124, 1.84666),
        (58.669, 1.158, None),
        (42.029, 2.254, 1.51823),  # 10
        (48.047, d11, None),
        (0.0, 4.0, 1.5168),
        (0.0, d13, None),  # 13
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
