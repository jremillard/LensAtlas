"""Zoom projection lens, 12 elements, 15.89 to 30.71 mm, f/2.29 to 3.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.79  # no value depends on it

POSITIONS = {  # d2, d11, d21, d23
    1: (2.64, 22.43, 34.0, 0.5018786),
    2: (5.29, 8.11, 45.67, 0.4960649),
    3: (1.01, 1.04, 57.02, 0.4714901),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-45.2301, 3.79673e-05, -8.75838e-08, 4.16658e-10, -1.13312e-12, 1.88606e-15),
    16: (-74.2508, 1.47626e-05, 8.87203e-08, -9.8935e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (188.331, 2.65, 1.48749),  # 1
        (-303.496, d2, None),
        (81.638, 2.0, 1.80139),
        (14.261, 4.85, None),
        (-64.747, 2.93, 1.8042),  # 5
        (79.411, 5.2, 1.6727),
        (-36.887, 3.38, None),
        (-15.018, 3.87, 1.8042),
        (-34.92, 0.2, None),
        (276.839, 2.57, 1.80518),  # 10
        (-73.119, d11, None),
        (26.967, 6.41, 1.60311),
        (-74.875, 5.64, None),
        (-31.408, 1.0, 1.7859),
        (25.349, 4.2, 1.66955),  # 15
        (-84.413, 0.2, None),
        (35.735, 8.45, 1.497),
        (-24.084, 1.15, None),
        (-309.498, 1.2, 1.8042),
        (19.1, 7.84, 1.48749),  # 20
        (-34.234, d21, None),
        (0.0, 3.0, 1.48745),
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
