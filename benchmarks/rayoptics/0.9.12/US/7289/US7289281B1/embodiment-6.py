"""Zoom projection lens, 12 elements, 16.76 to 24.75 mm, f/1.85 to 2.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.84  # no value depends on it

POSITIONS = {  # d8, d11, d13, d21, d25
    1: (34.54, 16.4, 1.66, 0.81, 23.50162),
    2: (4.06, 23.96, 5.49, 19.9, 23.50303),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8653, 1.474e-05, -6.168e-08, 3.536e-10, -9.183e-13, 1.132e-15),
    4: (-4.329, 4.185e-05, -1.837e-07, 8.647e-10, -2.541e-12, 3.431e-15),
}  # fmt: skip


def rows(d8, d11, d13, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (38.72, 2.2, 1.51633),  # 1
        (22.53, 6.34, None),
        (50.0, 3.5, 1.52996),
        (24.47, 11.62, None),
        (-29.9, 1.6, 1.60738),  # 5
        (55.36, 9.37, None),
        (-1218.55, 5.61, 1.834),
        (-45.56, d8, None),
        (54.47, 3.75, 1.71999),
        (-1201.92, 22.3, None),  # 10
        (0.0, d11, None),
        (62.75, 3.22, 1.49699),
        (-43.69, d13, None),
        (-35.28, 1.0, 1.834),
        (26.53, 5.05, 1.48749),  # 15
        (-27.43, 2.35, None),
        (-19.81, 1.1, 1.834),
        (122.58, 4.5, 1.48749),
        (-24.31, 3.9, None),
        (288.98, 6.19, 1.48749),  # 20
        (-26.5, d21, None),
        (67.14, 2.97, 1.80518),
        (-422.16, 2.0, None),
        (0.0, 23.61, 1.51633),
        (0.0, d25, None),  # 25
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
