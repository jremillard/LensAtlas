"""Zoom projection lens, 13 elements, 15.91 to 30.85 mm, f/2.29 to 3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d2, d9, d21, d25
    1: (1.04, 25.23, 34.0, 0.4774168),
    2: (4.92, 9.14, 46.21, 0.4627441),
    3: (1.04, 1.07, 58.15, 0.4508505),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-5.81492, 4.79363e-05, -7.55225e-08, 9.21022e-10, -5.40044e-12, 1.97402e-14),
    9: (0.0, -7.29898e-06, -1.30531e-08, 2.69415e-11, -1.97182e-13, 0.0),
    16: (112.793, 3.14361e-05, 1.37294e-08, -1.46667e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (170.58, 2.51, 1.5168),  # 1
        (-400.0, d2, None),
        (31.479, 2.0, 1.8042),
        (11.799, 6.24, None),
        (-30.112, 3.61, 1.6968),  # 5
        (98.368, 7.5, 1.84666),
        (-26.202, 1.36, None),
        (-14.622, 8.8, 1.80486),
        (-31.01, d9, None),
        (26.775, 5.31, 1.497),  # 10
        (-102.377, 0.2, None),
        (38.205, 3.1, 1.497),
        (142.853, 6.89, None),
        (-33.476, 1.0, 1.8061),
        (22.364, 4.54, 1.57135),  # 15
        (-173.046, 0.2, None),
        (37.644, 5.79, 1.56732),
        (-30.03, 0.21, None),
        (-179.99, 1.21, 1.8061),
        (22.257, 8.28, 1.48749),  # 20
        (-28.691, d21, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.63, None),
        (0.0, 3.0, 1.48745),
        (0.0, d25, None),  # 25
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
