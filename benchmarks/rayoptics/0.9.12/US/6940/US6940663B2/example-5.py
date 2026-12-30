"""Zoom lens, 8 elements, 39.18 to 174.83 mm, f/5.76 to 13.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (1.97, 13.09, 9.753902),
    2: (10.09, 4.97, 37.635634),
    3: (14.7, 0.36, 95.026532),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (11.5856, 1.89321e-05, 2.35471e-06, -4.82828e-08, 2.6676e-09),
    12: (-0.414522, 0.000159175, 4.27353e-06, -9.32039e-08, 4.56052e-09),
    13: (37.2751, -2.09291e-05, 8.79812e-07, -1.23836e-08, -1.76404e-11),
    14: (1.68201, -0.000100645, 4.08676e-07, -7.88733e-10, -1.24762e-10),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-70.593, 0.9, 1.84666),  # 1
        (-128.524, 0.15, None),
        (18.056, 2.4, 1.48749),
        (72.766, d4, None),
        (-99.5, 1.3, 1.805181),  # 5
        (-40.39, 0.7, 1.834807),
        (-53.667, 2.21, None),
        (-14.202, 0.8, 1.834),
        (-40.691, 2.16, None),
        (0.0, 1.2, None),  # 10
        (25.132, 3.0, 1.51633),
        (-15.614, d12, None),
        (-129.309, 2.9, 1.58306),
        (-34.181, 2.31, None),
        (-11.774, 1.2, 1.712995),  # 15
        (422.631, d16, None),  # 16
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
