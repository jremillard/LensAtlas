"""Zoom lens, 9 elements, 1 to 2.87 mm, f/2.87 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d14, d17, d19
    1: (3.54, 0.74, 0.5, 0.187692),
    2: (0.93, 1.84, 0.61, 0.180153),
    3: (0.31, 2.64, 0.69, 0.178051),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.843033, 0.0194116, -0.00381432, 0.100799, -0.181189),
}  # fmt: skip


def rows(d8, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (8.517, 0.41, 1.712995),  # 1
        (-48.127, 0.07, None),
        (7.281, 0.15, 1.834),
        (1.733, 0.47, None),
        (44.462, 0.15, 1.531717),  # 5
        (1.527, 0.38, None),
        (1.959, 0.33, 1.84666),
        (3.985, d8, None),
        (4.079, 0.29, 1.7433),
        (-4.16, 0.09, None),  # 10
        (0.0, 0.09, None),
        (0.937, 0.4, 1.712995),
        (-2.335, 0.1, 1.6727),
        (0.654, d14, None),
        (3.035, 0.36, 1.517417),  # 15
        (-1.479, 0.09, 1.84666),
        (-2.372, d17, None),
        (0.0, 0.36, 1.51633),
        (0.0, d19, None),  # 19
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
