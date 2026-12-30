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
    1: (1e10, 4.02, 37.5),
    2: (100.4, 3.43, 39.85),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-1.0, 3.3375e-05, 4.0119e-08, 5.0837e-11),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (31.772, 1.98, 1.804),  # 1
        (11.914, 6.86, None),
        (34.971, 3.25, 1.62004),
        (89.137, 6.56, None),
        (28.402, 1.68, 1.83481),  # 5
        (8.068, 2.25, None),
        (12.247, 4.3, 1.69895),
        (-8.245, 2.11, 1.804),
        (-57.332, d9, None),
        (-32.876, 2.82, 1.80518),  # 10
        (18.318, 3.58, 1.497),
        (-10.956, 0.5, None),
        (93.65, 1.91, 1.48749),
        (-20.253, d14, None),  # 14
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
