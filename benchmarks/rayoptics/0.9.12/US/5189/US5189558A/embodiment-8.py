"""Zoom lens, 9 elements, 6.9 to 38.8 mm, f/1.44 to 2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.35  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d19
    1: (0.6, 13.523, 3.589, 3.892, 0.131582),
    2: (7.48, 6.644, 2.2, 5.281, 0.131092),
    3: (12.823, 1.3, 5.481, 2.0, 0.132286),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00025835, -3.0075e-06, -3.2127e-08),
    16: (0.0, -0.00036853, 7.4935e-06, -5.2612e-07),
}  # fmt: skip


def rows(d5, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (41.7937, 1.2, 1.84666),  # 1
        (22.8622, 4.1, 1.60311),
        (-118.8556, 0.2, None),
        (19.1412, 3.0, 1.60311),
        (73.3694, d5, None),  # 5
        (80.3217, 0.9, 1.6968),
        (7.7697, 2.8, None),
        (-11.2903, 0.8, 1.60311),
        (10.5774, 2.0, 1.84666),
        (37.1339, d10, None),  # 10
        (0.0, 1.7, None),
        (7.95, 4.6, 1.6968),
        (-30.1367, 0.2, None),
        (29.28, 3.7303, 1.84666),
        (6.0792, d15, None),  # 15
        (7.5823, 3.1, 1.60311),
        (-32.4893, d17, None),
        (0.0, 6.0, 1.51633),
        (0.0, d19, None),  # 19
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
