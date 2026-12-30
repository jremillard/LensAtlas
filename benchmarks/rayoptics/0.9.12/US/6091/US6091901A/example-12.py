"""Zoom lens, 8 elements, 31.31 to 151.26 mm, f/4.6 to 13.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14, d16
    1: (2.21, 3.0, 16.44, 5.989858),
    2: (29.35, 14.64, 2.0, 70.084842),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (10.529, -0.0001287, -1.7078e-06, 6.0283e-08, -2.0709e-09),
    14: (0.0, 4.087e-05, 9.8153e-08, -3.2579e-09, 1.0826e-10),
    16: (0.0, -5.5657e-05, 1.6241e-07, -5.658e-10, 6.0893e-13),
}  # fmt: skip


def rows(d4, d10, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-566.609, 1.2, 1.66472),  # 1
        (20.313, 0.61, None),
        (21.227, 3.23, 1.68406),
        (-141.452, d4, None),
        (-86.672, 1.0, 1.881),  # 5
        (28.324, 1.89, 1.847),
        (409.33, 0.54, None),
        (18.381, 2.12, 1.63023),
        (351.36, 0.54, None),
        (0.0, d10, None),  # 10
        (-41.212, 1.0, 1.85364),
        (49.825, 2.3, None),
        (60.232, 5.0, 1.487),
        (-9.834, d14, None),
        (-14.06, 1.75, 1.64355),  # 15
        (88.878, d16, None),  # 16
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
print(json.dumps(out))
