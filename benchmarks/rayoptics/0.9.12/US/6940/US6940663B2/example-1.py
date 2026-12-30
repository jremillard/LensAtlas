"""Zoom lens, 9 elements, 39.13 to 174.73 mm, f/5.76 to 13.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d13, d17
    1: (2.35, 1.02, 12.75, 9.785357),
    2: (10.0, 0.9, 5.23, 35.0223),
    3: (13.76, 1.54, 0.82, 87.15005),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 5.72717e-05, 2.84551e-07, -9.50949e-09, 1.14519e-10),
    15: (0.0, -9.52128e-05, -3.93955e-07, 7.34778e-10, -5.70709e-11),
}  # fmt: skip


def rows(d4, d7, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-33.851, 0.9, 1.805181),  # 1
        (-53.249, 0.15, None),
        (21.532, 2.7, 1.48749),
        (-95.618, d4, None),
        (-22.243, 0.8, 1.800999),  # 5
        (84.168, 1.8, 1.84666),
        (-28.535, d7, None),
        (-34.916, 2.2, 1.51633),
        (-10.225, 0.8, 1.834),
        (-31.256, 1.48, None),  # 10
        (0.0, 1.2, None),
        (60.753, 3.1, 1.51948),
        (-14.243, d13, None),
        (-56.334, 2.7, 1.58306),
        (-29.802, 2.73, None),  # 15
        (-10.581, 1.2, 1.651597),
        (220.776, d17, None),  # 17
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
