"""Projection zoom lens, 15 elements, 34 to 61.29 mm, f/1.99 to 2.846. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d11, d13, d16, d24, d30
    1: (43.33, 21.29, 4.52, 5.08, 1.0, 7.204224),
    2: (16.67, 22.63, 9.22, 3.47, 23.23, 6.867518),
    3: (3.81, 9.94, 4.81, 19.37, 37.3, 6.42745),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -4.036e-06, 5.921e-09, -1.642e-12, -3.397e-14, 2.639e-18),
    4: (0.0, -1.062e-05, -1.151e-09, 4.503e-12, -8.911e-14, 4.454e-17),
}  # fmt: skip


def rows(d9, d11, d13, d16, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (33.11, 6.43, 1.8052),  # 1
        (22.43, 8.14, None),
        (82.38, 2.5, 1.5831),
        (33.63, 9.58, None),
        (-37.65, 1.8, 1.4875),  # 5
        (333.65, 4.12, 1.8052),
        (-92.09, 3.12, None),
        (-1001.22, 2.84, 1.7292),
        (-116.4, d9, None),
        (48.82, 5.0, 1.497),  # 10
        (3363.81, d11, None),
        (49.92, 3.38, 1.8052),
        (182.28, d13, None),
        (130.77, 1.5, 1.6398),
        (23.09, 5.52, 1.5163),  # 15
        (134.51, d16, None),
        (35.94, 5.01, 1.5163),
        (-52.92, 1.0, 1.6727),
        (28.27, 6.78, None),
        (-21.18, 1.35, 1.7205),  # 20
        (77.65, 8.18, 1.4875),
        (-27.15, 0.5, None),
        (109.01, 7.26, 1.497),
        (-40.36, d24, None),
        (87.05, 4.25, 1.8081),  # 25
        (-389.82, 1.51, None),
        (0.0, 31.74, 1.5163),
        (0.0, 7.5, 1.5163),
        (0.0, 19.5, 1.8052),
        (0.0, d30, None),  # 30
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
