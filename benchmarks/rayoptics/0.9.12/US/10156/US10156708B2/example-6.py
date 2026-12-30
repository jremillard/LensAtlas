"""Projection zoom lens, 8 elements, 16.9 to 20.28 mm, f/1.6 to 1.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.84  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (12.691, 0.75, 6.252),
    2: (6.314, 3.896, 6.298),
    3: (1.0, 7.028, 6.351),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.1515e-06, -4.9414e-08, 1.3814e-10, 0.0),
    4: (-0.7501, -2.8248e-05, -1.1195e-07, 4.1416e-10, -7.7085e-13),
    10: (-2.0, -5.8045e-05, -8.8805e-08, -3.8033e-10, -1.221e-12),
    11: (-1.0, 2.6899e-05, 9.1087e-09, -1.163e-10, -4.4205e-13),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (174.573, 1.4, 1.7432),  # 1
        (19.615, 2.562, None),
        (36.052, 2.2, 1.53116),
        (16.312, 8.698, None),
        (43.17, 3.6, 1.762),  # 5
        (-727.779, d6, None),
        (29.299, 4.2, 1.744),
        (-2418.371, 12.677, None),
        (0.0, 6.5, None),
        (-20.402, 1.6, 1.82115),  # 10
        (109.296, 3.296, None),
        (-48.795, 4.0, 1.59522),
        (-21.983, 0.1, None),
        (413.917, 8.0, 1.497),
        (-18.348, d15, None),  # 15
        (43.904, 4.4, 1.48749),
        (-184.265, d17, None),
        (0.0, 25.75, 1.5168),
        (0.0, 3.35, None),  # 19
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
