"""Zoom lens, 8 elements, 39 to 136 mm, f/5.3 to 12.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d15
    1: (2.7, 11.64, 11.19971),
    2: (1.5, 4.83, 42.05622),
    3: (0.25, 1.98, 87.97605),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 3.631e-05, 1.661e-07, -6.975e-10),
    12: (0.0, 5.211e-05, 3.105e-07, 1.071e-09),
}  # fmt: skip


def rows(d5, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (22.911, 1.8, 1.48749),  # 1
        (25.431, 1.68, None),
        (-22.195, 1.4, 1.7432),
        (88.75, 1.9, 1.66836),
        (-88.75, d5, None),  # 5
        (17.067, 5.3, 1.48749),
        (-15.901, 1.6, 1.80894),
        (-38.361, 1.09, None),
        (166.171, 3.0, 1.73077),
        (-31.123, 1.02, None),  # 10
        (0.0, d11, None),
        (-47.686, 2.8, 1.58547),
        (-21.576, 4.13, None),
        (-10.58, 1.8, 1.7725),
        (-70.382, d15, None),  # 15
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
