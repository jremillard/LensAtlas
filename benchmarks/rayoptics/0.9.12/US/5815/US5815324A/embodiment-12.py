"""Zoom lens, embodiment 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7
    1: (17.317, 10.58634),
    2: (13.612, 20.58829),
    3: (10.71, 33.31859),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.00048194, 2.5659e-06, -7.7243e-08, 1.1717e-10, 5.2725e-11, -2.6407e-12),
    2: (0.0, -0.00039105, 3.3311e-06, 3.7167e-08, -4.8424e-10, -1.0505e-10, 0.0),
    6: (0.0, 0.00035183, -1.3159e-05, 6.32e-07, -1.3491e-08, 1.2801e-10, -4.111e-13),
    7: (0.0, 0.00013547, -2.8511e-07, -3.7787e-09, -7.0867e-11, 9.0548e-13, -2.0558e-15),
}  # fmt: skip


def rows(d5, d7):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (37.719, 1.95, 1.84506),  # 1
        (22.058, 3.4, None),
        (88.706, 2.9, 1.48749),
        (-10.24, 0.92, None),
        (0.0, d5, None),  # 5
        (-9.639, 0.9, 1.51178),
        (-40.333, d7, None),  # 7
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
