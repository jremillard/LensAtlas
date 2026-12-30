"""Zoom projection lens, 12 elements, 15.94 to 30.88 mm, f/2.29 to 3.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d19, d23
    1: (24.85, 34.0, 0.4963455),
    2: (8.39, 47.73, 0.5100716),
    3: (1.05, 59.62, 0.5155086),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-12.8615, 5.04453e-05, -7.94271e-08, 4.98814e-10, -1.33664e-12, 3.21861e-15),
    14: (-35.0154, 2.62467e-05, 4.55817e-08, -3.63834e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (48.788, 2.0, 1.80139),  # 1
        (13.282, 5.31, None),
        (-76.551, 2.73, 1.8061),
        (82.92, 4.56, 1.75211),
        (-45.813, 4.36, None),  # 5
        (-14.253, 5.5, 1.8042),
        (-34.856, 0.2, None),
        (478.121, 2.65, 1.801),
        (-59.611, d9, None),
        (27.38, 5.49, 1.56907),  # 10
        (-90.092, 8.31, None),
        (-32.07, 1.0, 1.8042),
        (36.112, 3.7, 1.58313),
        (-93.385, 0.2, None),
        (38.028, 7.2, 1.497),  # 15
        (-24.639, 4.69, None),
        (-319.844, 1.2, 1.8042),
        (21.19, 8.28, 1.48749),
        (-30.912, d19, None),
        (-100.0, 3.0, 1.7495),  # 20
        (-44.0, 0.63, None),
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
