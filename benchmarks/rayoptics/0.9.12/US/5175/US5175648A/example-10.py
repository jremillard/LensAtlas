"""Zoom lens, 10 elements, 29.07 to 78.17 mm, f/3.22 to 7.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (9.6, 10.5, 8.506822),
    2: (5.06, 6.24, 23.66825),
    3: (1.6, 3.6, 46.49678),
}

ASPHERES = {  # surface: K, A4, A6
    13: (0.048083, 4.73156e-05, 9.53306e-08),
    15: (9.14536, 8.20679e-06, 1.2382e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-41.306, 0.8, 1.7725),  # 1
        (214.733, 0.5, None),
        (26.064, 1.0, 1.7859),
        (13.868, 2.5, None),
        (18.342, 3.6, 1.68893),  # 5
        (52.587, d6, None),
        (27.813, 2.5, 1.51633),
        (192.426, 0.2, None),
        (17.114, 2.21, 1.80518),
        (9.217, 4.0, 1.51823),  # 10
        (-38.755, 0.8, None),
        (-16.492, 2.0, 1.492),
        (-13.484, d13, None),
        (-31.825, 2.5, 1.492),
        (-35.627, 0.2, None),  # 15
        (-26.118, 2.5, 1.72825),
        (-15.199, 4.29, None),
        (-10.943, 1.2, 1.7725),
        (-258.791, d19, None),  # 19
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
