"""Zoom lens, 5 elements, 39.3 to 86.6 mm, f/3.6 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11
    1: (4.675, 10.793, 10.34773),
    2: (5.375, 5.366, 28.15073),
    3: (5.365, 2.04, 53.36985),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.5, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-1.0, 4.3908e-05, 6.397e-08, -8.3033e-10, -1.2806e-11, 2.2826e-13),
    8: (0.0, 4.2879e-05, 1.1443e-07, -2.6072e-10, -4.0034e-11, 0.0),
    10: (0.0, 5.2763e-06, 9.7538e-08, -4.6057e-09, 7.8205e-11, 1.3158e-13),
}  # fmt: skip


def rows(d4, d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (30.116, 1.8, 1.5168),  # 1
        (372.674, 0.92, None),
        (-17.427, 1.0, 1.77551),
        (-88.486, d4, None),
        (24.246, 3.5, 1.5168),  # 5
        (-16.165, 2.0, None),
        (0.0, d7, None),
        (-39.855, 4.0, 1.7552),
        (-32.3, 6.0, None),
        (-10.773, 1.044, 1.7495),  # 10
        (-36.126, d11, None),  # 11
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
