"""Zoom lens, 7 elements, 28.381 to 54.881 mm, f/4.1 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (10.2098, 7.146428),
    2: (5.8355, 19.273486),
    3: (3.0198, 34.367918),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-99.0, 5.381e-05, -8.323e-07, -5.029e-09, 1.014e-10),
    2: (6.91, 0.0001272, -3.605e-07, -1.576e-08, 5.002e-11),
    10: (-4.119, 4.964e-05, 5.815e-07, -3.636e-09, 9.267e-11),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-130.9715, 1.3814, 1.7424),  # 1
        (20.3972, 2.0093, None),
        (22.0524, 2.2604, 1.7552),
        (397.2898, 1.6325, 1.80384),
        (11.6248, 3.0139, 1.48749),  # 5
        (-24.3855, 2.2604, None),
        (121.4281, 2.6372, 1.5186),
        (-11.2719, 1.507, None),
        (0.0, d9, None),
        (-40.2721, 2.7628, 1.7424),  # 10
        (-31.8522, 5.6511, None),
        (-9.0519, 1.507, 1.62041),
        (-44.1496, d13, None),  # 13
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
