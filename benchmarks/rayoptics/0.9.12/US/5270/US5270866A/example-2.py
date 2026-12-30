"""Zoom lens, 8 elements, 100 to 188.9 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (50.27, 31.97, 49.17471),
    2: (26.33, 16.52, 88.587972),
    3: (2.21, 23.63, 105.617938),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 7.105e-08, 1.598e-11, -5.112e-16, -2.34e-20),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-1295.06, 4.72, 1.744),  # 1
        (50.4, 7.86, None),
        (58.45, 10.63, 1.72825),
        (149.56, d4, None),
        (54.94, 9.77, 1.51633),  # 5
        (-185.41, 0.42, None),
        (43.43, 13.55, 1.51633),
        (217.43, 1.93, None),
        (-159.29, 8.94, 1.80518),
        (38.19, 2.97, None),  # 10
        (115.08, 5.11, 1.72825),
        (-101.53, d12, None),
        (3490.42, 8.18, 1.6398),
        (-90.63, 4.76, None),
        (-65.39, 4.17, 1.60311),  # 15
        (257.28, d16, None),  # 16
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
