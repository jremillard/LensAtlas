"""Zoom lens, 8 elements, 52.5 to 9.25 mm, f/2.26 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (27.781, 2.9, 6.1, 5.0, 11.877187),
    2: (13.608, 17.073, 2.55, 8.55, 11.87433),
    3: (2.0, 28.681, 5.106, 5.994, 11.873353),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00014744, -3.3281e-07, -3.9797e-08),
    16: (0.0, -5.077e-05, 8.2764e-08, -2.6199e-10),
}  # fmt: skip


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (30.956, 1.5, 1.84666),  # 1
        (20.655, 1.4, None),
        (22.367, 5.1, 1.713),
        (-518.546, d4, None),
        (-48.256, 1.1, 1.7725),  # 5
        (8.438, 2.1, None),
        (12.788, 3.0, 1.84666),
        (22.14, d8, None),
        (0.0, d9, None),
        (17.606, 3.6, 1.7725),  # 10
        (-908.042, 6.2, None),
        (-16.748, 3.2, 1.80518),
        (24.715, 1.1, None),
        (147.895, 2.7, 1.691),
        (-35.094, 0.1, None),  # 15
        (23.471, 4.0, 1.713),
        (-21.402, d17, None),
        (0.0, 5.0, 1.5168),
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
