"""Zoom projection lens, 10 elements, 16.72 to 21.42 mm, f/1.95 to 2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.84  # no value depends on it

POSITIONS = {  # d4, d6, d9, d17, d22
    1: (19.72, 44.21, 10.61, 0.6, 12.8272),
    2: (17.22, 27.03, 16.59, 14.29, 12.83669),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.117e-05, -1.127e-07, 3.619e-10, -6.12e-13, 4.159e-16),
    2: (0.0, 1.982e-05, -1.527e-07, 3.935e-10, -3.409e-13, -7.9e-16),
}  # fmt: skip


def rows(d4, d6, d9, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (75.11, 3.0, 1.58313),  # 1
        (20.35, 11.79, None),
        (-45.67, 1.5, 1.48749),
        (50.11, d4, None),
        (-242.74, 4.72, 1.8061),  # 5
        (-50.01, d6, None),
        (40.66, 4.34, 1.60738),
        (-311.47, 15.76, None),
        (0.0, d9, None),
        (-196.78, 1.0, 1.834),  # 10
        (21.89, 4.94, 1.48749),
        (-27.53, 2.64, None),
        (-16.65, 1.2, 1.834),
        (49.19, 5.2, 1.48749),
        (-25.49, 2.19, None),  # 15
        (266.17, 7.69, 1.48749),
        (-22.85, d17, None),
        (66.65, 3.49, 1.7495),
        (-162.33, 2.0, None),
        (0.0, 23.61, 1.51633),  # 20
        (0.0, 18.0, 1.80518),
        (0.0, d22, None),  # 22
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
