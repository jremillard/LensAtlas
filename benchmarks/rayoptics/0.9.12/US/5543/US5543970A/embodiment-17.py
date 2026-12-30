"""Zoom lens, 8 elements, 52.5 to 9.24 mm, f/2.28 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d10, d11, d17, d19
    1: (26.906, 1.5, 6.0, 6.0, 13.785308),
    2: (13.039, 15.367, 2.407, 9.593, 13.787089),
    3: (1.0, 27.406, 5.353, 6.647, 13.786958),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -5.3927e-05, 3.5786e-08, -2.3485e-09),
    17: (0.0, 2.1957e-05, 7.4721e-08, -1.2133e-09),
}  # fmt: skip


def rows(d4, d10, d11, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (31.437, 1.4, 1.84666),  # 1
        (20.972, 1.5, None),
        (22.864, 4.9, 1.713),
        (-359.037, d4, None),
        (49.216, 1.0, 1.7725),  # 5
        (13.73, 2.3, None),
        (-21.802, 1.0, 1.713),
        (19.719, 1.6, None),
        (23.785, 2.1, 1.84666),
        (190.429, d10, None),  # 10
        (0.0, d11, None),
        (29.251, 3.5, 1.7725),
        (-32.011, 4.6, None),
        (-21.532, 1.6, 1.80518),
        (19.646, 1.4, None),  # 15
        (33.168, 6.0, 1.7725),
        (-13.621, d17, None),
        (0.0, 4.0, 1.5168),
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
