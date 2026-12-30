"""Zoom lens, 6 elements, 28.84 to 77.6 mm, f/4.9 to 13.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d12
    1: (3.02, 9.89, 7.004995),
    2: (4.0, 4.19, 28.529509),
    3: (2.86, 2.0, 50.821229),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.8161e-05, 4.8846e-07, -1.0393e-09, 0.0),
    3: (0.0, -0.00037729, -6.783e-06, 4.2756e-07, -5.2549e-09),
    4: (0.0, -6.2735e-05, -8.4121e-07, 2.6773e-07, -1.3962e-09),
    9: (0.0, 0.00010434, 2.286e-06, -4.9528e-08, 4.9207e-10),
    10: (0.0, -2.1368e-05, 2.7244e-06, -6.089e-08, 4.3466e-10),
}  # fmt: skip


def rows(d2, d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-33.0, 2.0, 1.58423),  # 1
        (-30.313, d2, None),
        (-15.65, 2.0, 1.58423),
        (-15.168, 0.2, None),
        (-148.747, 1.22, 1.80518),  # 5
        (27.082, 5.0, 1.51742),
        (-9.21, 1.0, None),
        (0.0, d8, None),
        (-49.774, 2.53, 1.58423),
        (-30.155, 4.18, None),  # 10
        (-9.1, 1.5, 1.741),
        (-46.318, d12, None),  # 12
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
