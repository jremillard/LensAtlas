"""Zoom lens, 7 elements, 40 to 63 mm, f/3.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11, d13
    1: (12.163, 1.282, 9.467823),
    2: (5.552, 16.317, 9.480715),
    3: (0.284, 35.185, 9.503998),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-4.53522, 2.28436e-06, -4.82469e-08, 1.41316e-10, -1.38128e-13),
}  # fmt: skip


def rows(d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (13.564, 2.3, 1.834),  # 1
        (42.333, 1.3, None),
        (-69.136, 0.8, 1.64769),
        (12.178, 4.86, None),
        (28.321, 0.8, 1.72825),  # 5
        (17.515, 2.7, 1.62041),
        (-23.841, d7, None),
        (-43.618, 3.6, 1.56732),
        (-16.194, 2.19, None),
        (-13.889, 1.3, 1.62041),  # 10
        (285.902, d11, None),
        (3576.68, 5.4, 1.491),
        (-50.263, d13, None),  # 13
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
