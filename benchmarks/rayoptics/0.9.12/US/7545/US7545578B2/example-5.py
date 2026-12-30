"""Zoom projection lens, 12 elements, 16.74 to 24.8 mm, f/1.85 to 2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.84  # no value depends on it

POSITIONS = {  # d8, d11, d13, d21, d26
    1: (45.28, 1.0, 2.98, 1.98, 9.157621),
    2: (16.72, 4.25, 6.7, 23.57, 9.165009),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8653, 5.198e-05, -1.738e-07, 5.671e-10, -1.123e-12, 1.127e-15),
    4: (-4.329, 5.904e-05, -1.937e-07, 5.736e-10, -1.251e-12, 1.377e-15),
}  # fmt: skip


def rows(d8, d11, d13, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (40.56, 2.2, 1.6968),  # 1
        (21.82, 6.89, None),
        (166.43, 3.0, 1.52996),
        (35.72, 11.71, None),
        (-28.9, 1.6, 1.48749),  # 5
        (58.39, 4.22, None),
        (153.32, 5.56, 1.834),
        (-53.07, d8, None),
        (45.25, 4.3, 1.6968),
        (-850.27, 27.2, None),  # 10
        (0.0, d11, None),
        (63.68, 1.99, 1.51633),
        (-5116.25, d13, None),
        (-47.54, 1.0, 1.834),
        (21.53, 5.97, 1.48749),  # 15
        (-22.4, 2.8, None),
        (-17.43, 1.1, 1.834),
        (-172.76, 4.28, 1.48749),
        (-21.72, 4.16, None),
        (572.64, 7.36, 1.48749),  # 20
        (-26.13, d21, None),
        (46.4, 3.43, 1.72151),
        (271.81, 2.0, None),
        (0.0, 28.0, 1.51633),
        (0.0, 18.0, 1.80518),  # 25
        (0.0, d26, None),  # 26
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
print(json.dumps(out))
