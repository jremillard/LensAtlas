"""Zoom lens, 6 elements, 28.95 to 78 mm, f/3.62 to 9.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (10.93, 7.63314),
    2: (3.47, 36.352854),
    3: (1.38, 58.068753),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-4550.0, 0.0001736, 1.074e-06, 1.431e-08, 1.0321e-10),
    9: (39.47, 9.469e-05, 9.227e-07, -1.975e-09, 1.524e-10),
    10: (0.0, 1.503e-06, 6.886e-07, -1.226e-08, 1.938e-10),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (-20.3, 1.5, 1.786),  # 1
        (-1084.93, 0.31, None),
        (164.15, 4.6, 1.575),
        (-10.18, 0.87, 1.84665),
        (-14.58, 1.82, None),  # 5
        (-145.17, 2.78, 1.48749),
        (-11.66, 0.7, None),
        (0.0, d8, None),
        (-58.0, 2.8, 1.66532),
        (-35.88, 4.82, None),  # 10
        (-10.01, 1.5, 1.72915),
        (-44.34, d12, None),  # 12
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
