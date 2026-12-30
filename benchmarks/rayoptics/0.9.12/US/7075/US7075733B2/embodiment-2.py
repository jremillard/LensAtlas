"""Zoom lens, 7 elements, 8.1 to 15.7 mm, f/2.84 to 3.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (11.58, 7.15, 3.47, 2.143369),
    2: (5.64, 11.31, 2.59, 2.138414),
    3: (0.65, 17.45, 1.2, 2.14284),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.00017506, 2.03087e-06, -3.81094e-08, 1.65002e-09),
    6: (-1.65377, 0.000570807, 1.04001e-07, 4.58874e-08, 0.0),
    12: (0.0, -2.4356e-05, -2.26966e-08, 4.72288e-09, -3.66244e-11),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-778.924, 2.5, 1.638539),  # 1
        (6.918, 3.57, None),
        (50.577, 2.5, 1.84666),
        (-74.47, d4, None),
        (0.0, 1.03, None),  # 5
        (6.361, 2.79, 1.73077),
        (58.02, 0.73, 1.698947),
        (5.84, 0.87, None),
        (20.744, 0.73, 1.84666),
        (8.821, 2.65, 1.696797),  # 10
        (-16.616, d11, None),
        (20.287, 2.21, 1.589129),
        (-2587.247, d13, None),
        (0.0, 2.0, 1.51633),
        (0.0, d15, None),  # 15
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
