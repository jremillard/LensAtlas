"""Zoom lens, 6 elements, 29.72 to 84.39 mm, f/4.6 to 10.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (12.94, 7.415297),
    2: (4.53, 38.00607),
    3: (2.15, 62.643955),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.000227917, -1.23887e-06, -3.52373e-08, 2.3911e-10),
    10: (0.0, 0.0, 2.64322e-07, -7.84775e-09, 7.53613e-11),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-31.131, 1.88, 1.882997),  # 1
        (169.917, 0.38, None),
        (68.562, 6.3, 1.583126),
        (-8.581, 1.5, 1.834807),
        (-13.086, 0.82, None),  # 5
        (-26.188, 3.09, 1.48749),
        (-11.653, 0.75, None),
        (0.0, d8, None),
        (-64.313, 3.0, 1.72782),
        (-25.223, 3.97, None),  # 10
        (-10.932, 2.13, 1.804),
        (-119.722, d12, None),  # 12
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
