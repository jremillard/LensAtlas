"""Zoom lens, 7 elements, 5.9 to 16.89 mm, f/3.6 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (10.731, 5.71, 1.257),
    2: (1.742, 8.993, 3.816),
    3: (1.211, 15.989, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.00047608656, -8.0680127e-05, 5.6917948e-06, -4.5353733e-07),
    6: (0.0, -0.00075860269, -2.6398771e-05, -1.9583039e-06, -1.2760804e-07),
    13: (0.0, -0.00024505436, 7.6993986e-06, -4.2542935e-07, 1.2290292e-08),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (21.246, 0.8, 1.85),  # 1
        (4.22, 1.247, None),
        (5.998, 1.191, 1.81895),
        (11.198, d4, None),
        (0.0, 0.0, None),  # 5
        (4.512, 2.015, 1.85),
        (-8.371, 0.71, 1.7028),
        (3.442, 0.615, None),
        (12.62, 0.789, 1.70349),
        (-27.987, d10, None),  # 10
        (-12.185, 0.7, 1.7467),
        (-43.363, 0.1, None),
        (13.761, 1.831, 1.71348),
        (-14.006, d14, None),
        (0.0, 0.5, 1.54426),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, 1.5168),
        (0.0, 0.8, None),  # 18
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
