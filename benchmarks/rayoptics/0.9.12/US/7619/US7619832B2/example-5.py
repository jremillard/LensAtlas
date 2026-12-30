"""Zoom lens, 7 elements, 6.01 to 11.99 mm, f/3.55 to 4.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.3  # no value depends on it

POSITIONS = {  # d7, d14, d18
    1: (9.85, 5.0, 0.948855),
    2: (3.04, 7.35, 0.954176),
    3: (1.0, 8.76, 0.948971),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0339452, 2.47151e-05, 0.000170872, -4.04778e-05, 6.93891e-06),
    10: (-3522.43, 0.00221925, 0.000125471, 3.61107e-05, 6.0943e-07),
    15: (-17.332, 0.000140872, 0.000309883, 0.0, 0.0),
    16: (-143.76, -0.00134966, 0.000476635, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (13.377, 1.0, 1.6968),  # 1
        (8.661, 3.2, None),
        (0.0, 12.0, 1.7725),
        (0.0, 0.72, None),
        (-11.096, 1.5, 1.84666),  # 5
        (-9.619, 0.6, 1.48749),
        (53.531, d7, None),
        (0.0, 0.3, None),
        (4.117, 2.1, 1.6935),
        (-136.716, 0.3, None),  # 10
        (-1001.639, 1.0, 1.80518),
        (3.673, 0.2, None),
        (5.134, 1.6, 1.64769),
        (-31.878, d14, None),
        (-8.349, 0.8, 1.58306),  # 15
        (-11.353, 1.2, None),
        (0.0, 1.25, 1.51633),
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
