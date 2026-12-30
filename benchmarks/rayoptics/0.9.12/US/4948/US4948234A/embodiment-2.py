"""Zoom lens, 12 elements, 9 to 27 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d6, d9, d23
    1: (0.6, 8.097, 8.315, 0.2663849),
    2: (7.074, 3.0, 6.938, 0.2662423),
    3: (12.212, 3.5, 1.3, 0.2662612),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, 0.00024822, 1.3801e-05, -4.0685e-07),
}  # fmt: skip


def rows(d4, d6, d9, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (20.672, 1.5, 1.84666),  # 1
        (15.3349, 0.55, None),
        (16.5, 6.0, 1.6968),
        (0.0, d4, None),
        (116.0978, 0.9, 1.6968),  # 5
        (9.2964, d6, None),
        (-17.4712, 0.9, 1.6968),
        (13.6071, 1.6, 1.84666),
        (0.0, d9, None),
        (0.0, 1.5, None),  # 10
        (9.4296, 6.1151, 1.7725),
        (-14.5653, 0.22, None),
        (-10.9767, 0.9, 1.84666),
        (11.6146, 1.0, None),
        (11.2918, 3.2, 1.7495),  # 15
        (-16.3413, 1.0, None),
        (0.0, 9.1, 1.51633),
        (0.0, 5.1, 1.54771),
        (0.0, 0.9, None),
        (0.0, 0.7, 1.51633),  # 20
        (0.0, 0.31, None),
        (0.0, 0.6, 1.48749),
        (0.0, d23, None),  # 23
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
