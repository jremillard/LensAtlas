"""Zoom lens, 7 elements, 36.2 to 67.59 mm, f/4.6 to 5.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d14, d16
    1: (5.5, 15.51, 5.41, 39.63836),
    2: (13.81, 9.89, 4.91, 44.93041),
    3: (22.25, 4.62, 4.61, 50.85694),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -3.917e-05, -3.86e-08, -1.616e-09),
    16: (0.0, 7.447e-05, 2.276e-07, 2.956e-09),
}  # fmt: skip


def rows(d4, d8, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (42.42, 5.5, 1.69679),  # 1
        (1137.89, 0.1, None),
        (497.78, 1.5, 1.84665),
        (101.62, d4, None),
        (-198.04, 1.1, 1.69679),  # 5
        (11.81, 3.45, None),
        (19.09, 3.1, 1.58306),
        (45.3, d8, None),
        (0.0, 0.5, None),
        (17.65, 3.5, 1.69679),  # 10
        (-34.72, 2.74, None),
        (-21.4, 1.0, 1.84665),
        (-99.52, 1.38, None),
        (0.0, d14, None),
        (-49.01, 2.0, 1.49171),  # 15
        (-30.52, d16, None),  # 16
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
out["f1"] = None  # this program cannot calculate it
out["f2"] = None  # this program cannot calculate it
out["f3"] = None  # this program cannot calculate it
out["f4"] = None  # this program cannot calculate it
print(json.dumps(out))
