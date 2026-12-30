"""Zoom lens, 10 elements, 29 to 67.8 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17, d18, d21
    1: (30.741, 0.088, 2.169, 36.324),
    2: (9.732, 6.085, 11.173, 36.32467),
    3: (0.745, 12.083, 20.177, 36.32599),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 9.8e-07, 1.14e-09, 1.51e-12),
}  # fmt: skip


def rows(d6, d17, d18, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (60.76, 1.85, 1.834),  # 1
        (19.66, 7.0, None),
        (-204.6, 1.5, 1.7725),
        (59.51, 2.1, None),
        (35.58, 3.7, 1.80518),  # 5
        (233.31, d6, None),
        (39.72, 3.2, 1.6516),
        (948.73, 1.8, None),
        (0.0, 0.7, None),
        (26.44, 4.0, 1.60311),  # 10
        (75.94, 0.28, None),
        (21.6, 4.6, 1.60729),
        (54.69, 1.0, None),
        (-838.54, 3.2, 1.84666),
        (16.16, 2.1, None),  # 15
        (100.37, 2.6, 1.69895),
        (-37.77, d17, None),
        (0.0, d18, None),
        (-60.59, 1.3, 1.7859),
        (666.96, 3.5, 1.53172),  # 20
        (-40.66, d21, None),  # 21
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
