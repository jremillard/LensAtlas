"""Zoom lens, 16 elements, 8.9 to 84.8 mm, f/2.43 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.45  # no value depends on it

POSITIONS = {  # d5, d12, d17, d19, d27, d31
    1: (2.486, 41.883, 1.0, 1.988, 2.0, 2.001256),
    2: (40.898, 2.565, 1.169, 11.017, 12.427, 2.003335),
    3: (95.614, 1.25, 1.244, 23.82, 6.704, 2.00628),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 6.6358e-06, 7.1481e-10, 4.9766e-11, 0.0),
    18: (0.0, -0.00010218, -1.2797e-06, 1.0173e-08, -3.4395e-10),
    20: (0.0, -3.4705e-05, 1.0595e-07, -4.3764e-09, 1.7721e-11),
    28: (0.0, -5.957e-06, -5.5853e-07, 1.1878e-08, -1.4101e-10),
}  # fmt: skip


def rows(d5, d12, d17, d19, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (171.427, 1.497, 1.84666),  # 1
        (114.665, 6.918, 1.4931),
        (-850.123, 0.1, None),
        (96.816, 4.523, 1.4931),
        (348.049, d5, None),  # 5
        (24.483, 2.0, 1.7545),
        (12.754, 11.729, None),
        (-33.584, 0.8, 1.52208),
        (21.063, 4.926, 1.84705),
        (-81.045, 0.838, None),  # 10
        (-40.184, 0.8, 1.74495),
        (99.136, d12, None),
        (0.0, 1.5, None),
        (12.436, 3.485, 1.7545),
        (-172.448, 1.166, None),  # 15
        (375.028, 0.8, 1.71675),
        (30.185, d17, None),
        (16.888, 1.922, 1.84666),
        (11.475, d19, None),
        (25.613, 0.8, 1.75),  # 20
        (14.963, 0.077, None),
        (15.312, 1.202, 1.7545),
        (16.98, 0.356, None),
        (16.249, 6.391, 1.4931),
        (-22.015, 1.962, None),  # 25
        (-13.823, 3.437, 1.84666),
        (-14.151, d27, None),
        (20.728, 2.834, 1.5251),
        (15.822, 1.307, None),
        (0.0, 3.0, 1.5168),  # 30
        (0.0, d31, None),  # 31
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
