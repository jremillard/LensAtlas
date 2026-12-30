"""Zoom projection lens, 13 elements, 16.74 to 24.73 mm, f/1.95 to 2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.83  # no value depends on it

POSITIONS = {  # d8, d10, d13, d18, d23, d28
    1: (15.42, 38.17, 7.83, 3.4, 2.67, 10.13541),
    2: (0.7, 22.75, 17.42, 5.63, 20.99, 10.12873),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.8653, 4.385e-05, -1.719e-07, 6.818e-10, -1.21e-12, 9.533e-16),
    4: (-4.329, 6.189e-05, -2.726e-07, 8.542e-10, -1.188e-12, -8.527e-16),
}  # fmt: skip


def rows(d8, d10, d13, d18, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (39.71, 1.9, 1.7495),  # 1
        (18.74, 5.94, None),
        (60.0, 2.8, 1.52996),
        (25.88, 10.46, None),
        (-24.46, 1.5, 1.60311),  # 5
        (135.39, 4.73, None),
        (-21784.11, 6.42, 1.60342),
        (-33.5, d8, None),
        (88.2, 3.71, 1.66998),
        (-173.86, d10, None),  # 10
        (36.32, 4.28, 1.5168),
        (-4185.69, 9.91, None),
        (0.0, d13, None),
        (-296.11, 1.0, 1.834),
        (19.95, 5.16, 1.48749),  # 15
        (-35.68, 0.49, None),
        (193.01, 1.79, 1.497),
        (-660.9, d18, None),
        (-19.09, 1.1, 1.834),
        (45.97, 5.27, 1.48749),  # 20
        (-27.41, 0.5, None),
        (110.17, 7.71, 1.48749),
        (-23.56, d23, None),
        (156.03, 2.83, 1.80518),
        (-106.43, 1.0, None),  # 25
        (0.0, 28.0, 1.5168),
        (0.0, 18.0, 1.80518),
        (0.0, d28, None),  # 28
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
