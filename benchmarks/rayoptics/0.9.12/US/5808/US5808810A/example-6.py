"""Zoom lens, 6 elements, 5.15 to 14.935 mm, f/2.87 to 4.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d2, d6, d7, d13, d18
    1: (2.4, 7.69, 8.132, 1.2, 4.27574),
    2: (7.627, 2.463, 5.775, 3.557, 4.275785),
    3: (8.89, 1.2, 1.2, 8.132, 4.274672),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 3.518e-05, 4.8223e-05, -2.4581e-06, -8.5903e-08, -2.7065e-09),
    6: (0.0, -0.00083375, 2.4997e-05, -5.3112e-06, -1.652e-08, -4.5693e-09),
    8: (0.0, -0.00044694, 2.0103e-06, -1.2654e-06, 7.0664e-08, -1.6197e-09),
    12: (0.0, -0.00024111, -2.2362e-05, 2.4e-06, -1.4152e-07, 2.4852e-09),
}  # fmt: skip


def rows(d2, d6, d7, d13, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (22.9641, 2.4, 1.48749),  # 1
        (130.1172, d2, None),
        (-429.8425, 0.8, 1.60311),
        (3.7788, 1.9, None),
        (63.8413, 2.0, 1.80518),  # 5
        (-40.8753, d6, None),
        (0.0, d7, None),
        (6.1854, 3.9, 1.58913),
        (-74.9799, 0.15, None),
        (22.5208, 0.8, 1.84666),  # 10
        (6.7746, 1.0, None),
        (15.5782, 2.3, 1.713),
        (-15.421, d13, None),
        (0.0, 3.2222, 1.51633),
        (0.0, 1.7778, 1.617),  # 15
        (0.0, 1.1111, None),
        (0.0, 0.8333, 1.51633),
        (0.0, d18, None),  # 18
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
