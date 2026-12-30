"""Zoom lens, 10 elements, 6.161 to 60.2 mm, f/1.67 to 2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d10, d12, d18, d21
    1: (1.0, 20.353, 8.497, 2.019, 1.9381),
    2: (15.02, 6.333, 3.353, 7.163, 1.9384),
    3: (18.762, 2.591, 6.782, 3.734, 1.9401),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (-0.274177, -1.31128e-06, -7.58237e-07, -8.43873e-09, 3.01261e-10, -1.17026e-13, -1.30468e-13),
    12: (17.8535, 6.07434e-05, -5.50251e-07, 7.86301e-09, -4.02727e-10, 6.03112e-12, -7.14396e-14),
    15: (35.3841, 5.16095e-05, 1.40187e-06, 1.61737e-09, 1.78314e-10, -1.98764e-11, 1.07424e-13),
    16: (-3.74641, 0.000128704, 3.2444e-06, 2.36725e-08, -4.29119e-10, 1.98064e-13, -1.25096e-13),
}  # fmt: skip


def rows(d5, d10, d12, d18, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (40.48, 1.0, 1.80518),  # 1
        (22.263, 6.5, 1.58913),
        (-86.385, 0.15, None),
        (19.537, 2.5, 1.60311),
        (34.061, d5, None),  # 5
        (34.061, 0.7, 1.7725),
        (7.704, 2.81, None),
        (-9.296, 0.7, 1.7725),
        (8.159, 2.5, 1.84666),
        (-202.944, d10, None),  # 10
        (20.149, 2.8, 1.51565),
        (-40.032, d12, None),
        (-12.289, 0.7, 1.84666),
        (-52.539, 0.15, None),
        (69.448, 2.4, 1.51565),  # 15
        (-15.345, 0.15, None),
        (72.398, 4.4, 1.51633),
        (-11.254, d18, None),
        (0.0, 20.0, 1.58913),
        (0.0, 3.8, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
