"""Zoom lens, 5 elements, 95 to 150 mm, f/8.8 to 13.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11
    1: (17.946, 103.692506),
    2: (8.9, 120.973733),
    3: (1.5, 143.294955),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    10: (0.0, -2.1144e-05, -1.4834e-07, 1.6892e-09, -9.3879e-12, 2.2957e-14, -1.6219e-17, 0.0),
    11: (-1.0, -1.0983e-05, -1.2429e-07, 1.388e-09, -6.3101e-12, 8.6841e-15, 1.2597e-17, -1.8147e-20),
}  # fmt: skip


def rows(d5, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-192.404, 1.09, 1.58913),  # 1
        (23.915, 3.503, None),
        (27.076, 3.935, 1.5251),
        (89.163, 3.5, None),
        (0.0, d5, None),  # 5
        (36.863, 6.035, 1.48749),
        (-591.128, 0.1, None),
        (69.693, 8.055, 1.5168),
        (-102.695, 5.374, None),
        (51.548, 2.909, 1.5834),  # 10
        (24.695, d11, None),  # 11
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
