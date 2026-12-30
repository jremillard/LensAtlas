"""Zoom lens, 12 elements, 28.8 to 101.93 mm, f/4.2 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d11, d16, d22
    1: (0.98, 8.81, 2.8, 10.82, 7.040272),
    2: (1.71, 4.74, 6.44, 5.05, 25.57651),
    3: (3.51, 0.94, 9.76, 1.32, 55.82496),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (5.02, -6.76e-05, -3.34e-07, 0.0),
    16: (-2.65, -0.000112, 1.24e-07, -1.1e-09),
}  # fmt: skip


def rows(d2, d6, d11, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (261.44, 2.4, 1.51633),  # 1
        (-50.37, d2, None),
        (-34.45, 1.2, 1.804),
        (19.52, 1.35, None),
        (21.12, 2.9, 1.84665),  # 5
        (153.65, d6, None),
        (15.59, 0.9, 1.84665),
        (11.39, 4.5, 1.48749),
        (-20.96, 0.9, 1.84665),
        (-29.92, 0.8, None),  # 10
        (0.0, d11, None),
        (-24.41, 2.48, 1.80518),
        (-46.79, 0.23, None),
        (-39.64, 1.0, 1.65159),
        (137.86, 5.8, 1.77249),  # 15
        (-14.51, d16, None),
        (-28.3, 2.3, 1.84665),
        (-19.96, 0.3, None),
        (-25.92, 1.3, 1.69679),
        (-87.84, 3.58, None),  # 20
        (-18.45, 1.5, 1.77249),
        (320.35, d22, None),  # 22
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
