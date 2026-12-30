"""Zoom lens, 6 elements, 36 to 77 mm, f/4.4 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (10.15, 14.23237),
    2: (3.59, 36.47591),
    3: (0.05, 62.13798),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.582e-05, 1.977e-06, 1.37e-08, 2.035e-10, -8.096e-12, -5.891e-14),
    2: (0.0, 0.0001198, 2.615e-06, 1.521e-08, 8.628e-10, -7.193e-12, -2.013e-13),
    4: (0.0, -1.238e-05, -1.538e-07, 2.674e-09, 7.382e-11, -2.453e-13, -4.134e-14),
    11: (-1.0, 6.532e-06, -1.397e-07, -1.19e-09, -7.419e-12, -1.132e-14, 1.729e-15),
    12: (-1.0, 2.417e-05, -5.041e-08, -6.779e-09, 3.424e-13, 2.95e-13, 6.475e-16),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-38.87, 1.38, 1.5949),  # 1
        (-45.07, 0.04, None),
        (0.0, 4.75, None),
        (-33.96, 1.38, 1.5949),
        (30.12, 0.05, None),  # 5
        (28.6, 3.04, 1.4938),
        (-19.72, 0.1, None),
        (-304.49, 3.04, 1.4938),
        (-13.93, d9, None),
        (-35.0, 3.38, 1.5949),  # 10
        (-13.87, 2.93, None),
        (-9.75, 1.84, 1.5387),
        (53.01, d13, None),  # 13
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
out["back_1"] = None  # this program cannot calculate it
out["back_2"] = None  # this program cannot calculate it
out["back_3"] = None  # this program cannot calculate it
print(json.dumps(out))
