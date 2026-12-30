"""Zoom lens, 7 elements, 3.7 to 11 mm, f/2.8 to 4.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.18  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (11.278, 3.38, 3.236, 1.225993),
    2: (4.711, 7.938, 2.639, 1.268596),
    3: (1.5, 15.835, 0.562, 1.171269),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.8053, 0.001162, 9.5462e-06, 2.0237e-06, -2.884e-08, 0.0),
    6: (-204.29, -0.00083358, -0.00031617, -1.2511e-05, 1.5435e-05, -3.546e-06),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (16.705, 0.8, 1.77377),  # 1
        (3.391, 1.322, None),
        (5.368, 1.754, 1.84666),
        (8.849, d4, None),
        (0.0, 0.1, None),  # 5
        (25.241, 0.8, 1.48749),
        (3.517, 1.317, 1.8061),
        (-108.976, 0.902, 1.84666),
        (5.054, 0.38, None),
        (7.436, 1.683, 1.48749),  # 10
        (-4.738, d11, None),
        (10.056, 1.148, 1.618),
        (59.062, d13, None),
        (0.0, 1.7, 1.5168),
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
