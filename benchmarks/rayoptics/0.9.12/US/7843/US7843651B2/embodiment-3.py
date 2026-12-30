"""Wide-angle lens, 8 elements, 15.45 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.77  # no value depends on it

POSITIONS = {  # object distance, d10, d15
    1: (1e10, 4.46, 37.5),
    2: (101.0, 3.87, 39.78),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-1.0, 2.7663e-05, 7.0178e-08, -4.6659e-10),
}  # fmt: skip


def rows(d10, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (32.58, 1.8, 1.804),  # 1
        (13.73, 0.18, 1.52972),
        (10.829, 9.39, None),
        (26.117, 3.39, 1.62004),
        (143.44, 4.91, None),  # 5
        (39.274, 1.5, 1.83481),
        (8.369, 2.85, None),
        (13.553, 4.39, 1.69895),
        (-8.287, 1.2, 1.804),
        (-43.58, d10, None),  # 10
        (-30.549, 1.62, 1.80518),
        (17.04, 3.65, 1.497),
        (-10.875, 0.52, None),
        (139.65, 1.96, 1.48749),
        (-18.907, d15, None),  # 15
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
