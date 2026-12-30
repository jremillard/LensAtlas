"""Zoom projection lens, 12 elements, 15.94 to 30.9 mm, f/2.29 to 3.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d9, d20, d24
    1: (23.51, 34.36, 0.4901293),
    2: (7.99, 48.2, 0.4699675),
    3: (1.04, 60.24, 0.4325191),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-12.1699, 5.22988e-05, -8.33808e-08, 5.02291e-10, -1.28153e-12, 3.20922e-15),
    15: (-70.8172, 1.53913e-05, 3.6221e-08, -3.25558e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (46.332, 2.0, 1.8061),  # 1
        (13.009, 5.59, None),
        (-49.364, 3.01, 1.713),
        (47.781, 4.78, 1.72825),
        (-48.629, 4.77, None),  # 5
        (-14.058, 2.65, 1.8042),
        (-29.312, 0.2, None),
        (-2968.193, 3.07, 1.801),
        (-45.204, d9, None),
        (28.772, 5.19, 1.497),  # 10
        (-99.253, 0.64, None),
        (58.465, 4.0, 1.48749),
        (163.578, 8.15, None),
        (-27.604, 5.47, 1.80139),
        (-104.975, 0.2, None),  # 15
        (37.299, 6.99, 1.497),
        (-24.475, 0.35, None),
        (-1221.832, 1.47, 1.7859),
        (18.953, 7.99, 1.48749),
        (-40.424, d20, None),  # 20
        (-100.0, 3.0, 1.7552),
        (-44.0, 0.63, None),
        (0.0, 3.0, 1.48745),
        (0.0, d24, None),  # 24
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
