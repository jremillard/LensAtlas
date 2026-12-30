"""Zoom lens, 7 elements, 39.157 to 101.993 mm, f/4.6 to 9.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (16.12, 7.019978),
    2: (7.71, 31.101333),
    3: (2.5, 69.95994),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.7489, 1.00234e-05, 1.08585e-08, 1.88892e-09, 7.66249e-11),
    11: (0.46689, -8.07997e-06, -2.81752e-08, -3.12182e-10, -9.78419e-13),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (17.492, 2.12, 1.56732),  # 1
        (41.791, 1.53, None),
        (-15.702, 1.5, 1.835),
        (17.199, 0.1, None),
        (15.851, 4.57, 1.58913),  # 5
        (-16.093, 0.73, None),
        (67.454, 3.69, 1.58313),
        (-23.919, 0.5, None),
        (0.0, d9, None),
        (-66.431, 3.02, 1.70154),  # 10
        (-21.513, 3.04, None),
        (-14.6, 1.5, 1.7433),
        (-412.592, 2.74, None),
        (-22.662, 1.8, 1.48749),
        (-43.322, d15, None),  # 15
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
