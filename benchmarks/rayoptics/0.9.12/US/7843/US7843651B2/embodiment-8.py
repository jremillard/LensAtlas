"""Wide-angle lens, 8 elements, 15.45 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.77  # no value depends on it

POSITIONS = {  # object distance, d9, d14
    1: (1e10, 3.58, 36.82),
    2: (100.4, 3.06, 39.28),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.0, 4.5031e-06, -1.3514e-08, 2.084e-11),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (61.956, 1.8, 1.804),  # 1
        (14.683, 5.19, None),
        (34.196, 3.71, 1.72825),
        (151.703, 8.76, None),
        (20.983, 1.5, 1.83481),  # 5
        (7.368, 2.64, None),
        (12.276, 5.57, 1.68893),
        (-7.794, 1.2, 1.804),
        (-153.334, d9, None),
        (-36.275, 1.26, 1.80518),  # 10
        (17.436, 4.09, 1.497),
        (-9.777, 0.5, None),
        (124.043, 2.26, 1.48749),
        (-20.178, d14, None),  # 14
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m"] = magnification(lens)
print(json.dumps(out))
