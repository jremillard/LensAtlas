"""Zoom lens, 11 elements, 28.8 to 101.9 mm, f/4.6 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d19, d21
    1: (3.7, 13.819, 4.6, 4.5),
    2: (14.355, 6.497, 4.584, 23.7),
    3: (28.202, 1.3, 5.032, 50.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 7.7132e-05, 3.3027e-07, -2.4906e-09, 3.8477e-11),
}  # fmt: skip


def rows(d5, d15, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-104.875, 2.0, 1.834),  # 1
        (37.289, 5.0, 1.51742),
        (-81.218, 0.2, None),
        (36.476, 4.5, 1.58904),
        (-143.16, d5, None),  # 5
        (-30.721, 1.0, 1.7725),
        (12.824, 0.79, None),
        (17.361, 3.0, 1.78472),
        (-92.818, 1.5, None),
        (0.0, 2.5, None),  # 10
        (41.299, 3.88, 1.51633),
        (-24.718, 0.75, None),
        (-30.967, 1.2, 1.80518),
        (21.69, 5.2, 1.6968),
        (-14.215, d15, None),  # 15
        (-52.404, 3.5, 1.78472),
        (-19.536, 1.25, None),
        (-20.076, 1.6, 1.7725),
        (-393.642, d19, None),
        (-18.326, 2.2, 1.72916),  # 20
        (-140.087, d21, None),  # 21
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
