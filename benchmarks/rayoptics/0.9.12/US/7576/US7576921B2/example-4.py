"""Zoom projection lens, 12 elements, 16.74 to 24.4 mm, f/1.95 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.83  # no value depends on it

POSITIONS = {  # d6, d8, d10, d13, d16, d21, d26
    1: (5.06, 19.05, 44.29, 0.87, 1.43, 2.08, 10.28315),
    2: (5.06, 8.42, 40.17, 5.75, 3.75, 9.64, 10.31232),
    3: (5.06, 1.43, 31.43, 11.09, 4.33, 19.45, 10.35886),
    4: (5.26, 18.38, 44.29, 0.87, 1.43, 2.08, 10.29432),
    5: (4.81, 19.9, 44.29, 0.87, 1.43, 2.08, 10.28262),
    6: (5.26, 0.75, 31.43, 11.09, 4.33, 19.45, 10.38939),
    7: (4.81, 2.28, 31.43, 11.09, 4.33, 19.45, 10.35772),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 5.546e-05, -2.429e-07, 8.648e-10, -1.629e-12, 1.095e-15),
    4: (0.0, 4.557e-05, -2.782e-07, 8.09e-10, -1.241e-12, -6.886e-16),
}  # fmt: skip


def rows(d6, d8, d10, d13, d16, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (38.216, 2.5, 1.749),  # 1
        (18.693, 6.47, None),
        (100.0, 2.88, 1.529),
        (30.723, 9.72, None),
        (-26.038, 1.8, 1.603),  # 5
        (159.909, d6, None),
        (551.098, 6.38, 1.603),
        (-35.233, d8, None),
        (97.824, 3.37, 1.834),
        (-495.963, d10, None),  # 10
        (39.781, 4.25, 1.516),
        (-8480.044, 14.85, None),
        (0.0, d13, None),
        (290.288, 1.8, 1.834),
        (20.719, 5.97, 1.487),  # 15
        (-39.876, d16, None),
        (-22.238, 2.06, 1.834),
        (45.751, 5.4, 1.487),
        (-33.07, 0.5, None),
        (83.02, 8.41, 1.487),  # 20
        (-27.762, d21, None),
        (145.159, 3.35, 1.784),
        (-124.9, 1.0, None),
        (0.0, 33.44, 1.516),
        (0.0, 18.0, 1.805),  # 25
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
