"""Viewfinder, 4 elements, 52.09 to 50.35 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9
    1: (2.37, 2.25),
    2: (0.7, 4.0),
    3: (4.01, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (4.46726, -1.0147e-05, 2.02087e-09, -2.74473e-10, 2.55254e-13),
    8: (-10.3105, 3.28785e-05, -1.86356e-07, 5.74535e-10, -1.52724e-12),
    10: (-0.502569, 1.16932e-05, -1.38784e-08, 5.27327e-11, 1.05579e-12),
}  # fmt: skip


def rows(d7, d9):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6, None),  # 1
        (0.0, 1.0, 1.58306),
        (0.0, 3.3, None),
        (0.0, 82.84, 1.51633),
        (0.0, 0.5, None),  # 5
        (0.0, 1.75, 1.58306),
        (44.429, d7, None),
        (28.931, 4.5, 1.5247),
        (-47.741, d9, None),
        (19.186, 5.37, 1.5247),  # 10
        (-122.201, 3.02, None),
        (-314.833, 2.15, 1.64769),
        (15.281, 22.0, None),
        (0.0, 0.0, None),  # 14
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
