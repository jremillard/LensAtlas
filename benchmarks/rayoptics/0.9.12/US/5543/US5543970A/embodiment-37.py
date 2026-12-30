"""Zoom lens, 9 elements, 7.7 to 58.4 mm, f/1.63 to 2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d10, d11, d19, d21
    1: (30.461, 1.4, 11.0, 6.0, 5.676138),
    2: (15.938, 15.923, 5.503, 11.47, 5.685032),
    3: (1.0, 30.861, 9.104, 7.896, 5.675526),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, 0.00027392, -6.6226e-07, 7.0141e-08),
}  # fmt: skip


def rows(d4, d10, d11, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (30.581, 1.3, 1.84666),  # 1
        (20.325, 1.5, None),
        (21.922, 5.7, 1.713),
        (-1067.213, d4, None),
        (42.31, 0.9, 1.805),  # 5
        (11.119, 3.0, None),
        (-30.601, 0.9, 1.7725),
        (13.279, 1.4, None),
        (16.761, 2.6, 1.76182),
        (-184.356, d10, None),  # 10
        (0.0, d11, None),
        (13.173, 4.8, 1.60311),
        (103.283, 0.1, None),
        (14.126, 3.1, 1.67),
        (32.754, 0.7, None),  # 15
        (131.179, 1.3, 1.84666),
        (13.177, 1.4, None),
        (13.414, 2.4, 1.60311),
        (104.28, d19, None),
        (0.0, 4.0, 1.5168),  # 20
        (0.0, d21, None),  # 21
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
