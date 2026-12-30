"""Zoom lens, 6 elements, 30.5 to 87 mm, f/4.26 to 12.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13
    1: (0.255, 2.533, 11.849, 7.003),
    2: (3.818, 5.007, 5.812, 22.483),
    3: (5.665, 7.971, 1.0, 49.976),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 0.000129274, 1.10773e-07, 8.7809e-09, 1.04715e-10),
    12: (-0.6189, 7.01015e-05, -2.35355e-07, 4.25966e-09, -4.07875e-11),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-33.415, 2.0, 1.84666),  # 1
        (147.224, 0.1, None),
        (25.297, 3.469, 1.55963),
        (-68.702, d4, None),
        (17.24, 2.693, 1.84666),  # 5
        (35.617, 3.19, None),
        (0.0, d7, None),
        (-12.397, 2.166, 1.84666),
        (-22.647, 0.905, None),
        (44.141, 3.249, 1.52542),  # 10
        (-13.534, d11, None),
        (-12.025, 1.5, 1.52542),
        (73.816, d13, None),  # 13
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
