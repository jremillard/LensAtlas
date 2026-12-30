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
    1: (1e10, 3.62, 36.82),
    2: (100.0, 3.08, 39.26),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-1.0, -6.7707e-07, -5.2774e-08, 1.0969e-11),
}  # fmt: skip


def rows(d10, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (54.598, 1.8, 1.804),  # 1
        (17.0, 0.18, 1.52972),
        (12.976, 6.75, None),
        (35.818, 3.43, 1.72825),
        (176.567, 8.0, None),  # 5
        (22.396, 1.5, 1.83481),
        (7.583, 2.37, None),
        (11.878, 5.61, 1.68893),
        (-7.674, 1.2, 1.804),
        (-138.141, d10, None),  # 10
        (-32.577, 1.2, 1.80518),
        (17.94, 4.07, 1.497),
        (-9.786, 0.5, None),
        (101.239, 2.27, 1.48749),
        (-20.455, d15, None),  # 15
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
