"""Zoom lens, 17 elements, 28.78 to 131.95 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d16, d19, d24, d30
    1: (2.5, 18.5, 1.0, 1.0, 10.0, 42.009764),
    2: (17.48, 10.78, 5.28, 5.47, 5.53, 46.468157),
    3: (34.67, 1.93, 8.67, 9.74, 1.26, 50.718844),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -3.16969e-06, 1.00679e-08, -4.1218e-10, 3.59446e-12),
    26: (0.0, 3.60688e-06, 4.0826e-09, -6.90124e-12, 7.59334e-15),
}  # fmt: skip


def rows(d5, d13, d16, d19, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (147.764, 2.5, 1.84666),  # 1
        (59.497, 9.2, 1.6968),
        (-4592.122, 0.2, None),
        (46.818, 6.0, 1.713),
        (102.324, d5, None),  # 5
        (72.354, 1.2, 1.83481),
        (14.889, 6.9, None),
        (-61.033, 1.1, 1.804),
        (45.05, 0.2, None),
        (26.913, 5.2, 1.84666),  # 10
        (-35.623, 0.6, None),
        (-28.762, 1.1, 1.83481),
        (170.557, d13, None),
        (28.352, 1.0, 1.834),
        (17.403, 4.0, 1.58313),  # 15
        (-39.675, d16, None),
        (34.251, 3.8, 1.51633),
        (-19.229, 1.0, 1.84666),
        (-69.648, d19, None),
        (-722.481, 2.5, 1.84666),  # 20
        (-27.376, 1.0, 1.6516),
        (28.441, 2.4, None),
        (-29.261, 1.0, 1.834),
        (-105.646, d24, None),
        (66.231, 8.2, 1.6968),  # 25
        (-28.677, 0.2, None),
        (108.469, 3.9, 1.60311),
        (-102.777, 3.8, None),
        (-27.6, 2.0, 1.84666),
        (-69.072, d30, None),  # 30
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
