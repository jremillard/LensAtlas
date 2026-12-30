"""Zoom lens, 9 elements, 6.62 to 31.74 mm, f/3.41 to 4.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d7, d11, d14, d16
    1: (0.57, 10.77, 0.47, 3.35, 4.04),
    2: (5.41, 5.89, 2.62, 6.91, 3.32),
    3: (10.11, 0.43, 0.25, 11.39, 2.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.35458e-05, -2.41873e-07, 0.0, 0.0),
    2: (0.0, 1.27194e-05, -1.28219e-08, 0.0, 0.0),
    3: (0.0, 0.000393377, -4.71194e-06, 7.44028e-08, -1.26789e-09),
    4: (-0.854, 0.000385073, 1.09184e-05, -6.06903e-09, 3.00577e-09),
    9: (-0.89, 0.000737916, 1.63555e-05, -1.04707e-07, -1.09038e-07),
    11: (0.0, 0.00145721, 4.23048e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d7, d11, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (12.998, 3.45, 1.43875),  # 1
        (-56.964, d2, None),
        (-29.93, 0.8, 1.8061),
        (9.186, 2.19, None),
        (-9.158, 0.7, 1.58913),  # 5
        (27.313, 1.48, 1.92286),
        (-29.143, d7, None),
        (0.0, 0.37, None),
        (7.8, 2.2, 1.77377),
        (-6.8, 0.61, 1.68893),  # 10
        (20.54, d11, None),
        (5.367, 2.08, 1.883),
        (-114.106, 0.51, 2.00069),
        (4.18, d14, None),
        (28.481, 2.35, 1.80518),  # 15
        (-14.752, d16, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.62, None),  # 20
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
