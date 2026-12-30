"""Zoom lens, 10 elements, 39 to 216.01 mm, f/5.8 to 13.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d11, d16
    1: (2.5, 4.73, 13.27, 9.327271),
    2: (4.34, 4.73, 10.44, 16.96135),
    3: (14.63, 0.5, 5.55, 50.34238),
    4: (17.46, 0.5, 2.72, 102.943),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 6.7049e-05, 7.0405e-09, 0.0),
    12: (0.0, 7.81e-05, 1.7716e-07, 2.4679e-09),
}  # fmt: skip


def rows(d5, d8, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-26.647, 1.0, 1.72752),  # 1
        (100.0, 2.65, 1.8467),
        (-45.428, 0.1, None),
        (59.163, 3.0, 1.497),
        (-49.2, d5, None),  # 5
        (-30.843, 1.2, 1.83481),
        (16.085, 4.8, 1.85266),
        (92.858, d8, None),
        (13.505, 1.4, 1.84666),
        (9.3, 6.23, 1.58636),  # 10
        (-30.25, d11, None),
        (-114.325, 2.8, 1.58547),
        (-29.665, 4.25, None),
        (-9.924, 1.0, 1.74422),
        (200.0, 2.14, 1.84666),  # 15
        (-202.928, d16, None),  # 16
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
