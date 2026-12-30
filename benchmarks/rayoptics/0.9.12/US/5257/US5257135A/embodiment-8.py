"""Zoom lens, 7 elements, 36 to 78 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d10, d14
    1: (3.0, 5.654, 7.0, 45.65344),
    2: (9.89, 4.186, 4.0, 53.62277),
    3: (26.032, 3.0, 1.0, 61.30986),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 2.7937e-06, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, 1.3547e-05, 9.0872e-08, 8.194e-12, -5.0521e-13, 7.952e-16),
    9: (0.0, -1.5157e-05, -5.9136e-08, -1.0434e-10, -1.1108e-12, -1.9732e-14),
    11: (0.0, -2.7335e-05, -1.3721e-07, -1.0661e-09, -1.2969e-11, -1.0546e-13),
    12: (0.0, 3.2152e-05, 6.6105e-08, -1.5678e-09, -3.1317e-11, -2.7964e-13),
    13: (0.0, -4.3836e-05, -1.8729e-07, -5.06e-09, -1.4052e-11, 7.6948e-14),
    14: (0.0, 7.4836e-07, 5.1282e-09, 3.8429e-10, 2.4264e-12, 1.0234e-14),
}  # fmt: skip


def rows(d5, d9, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (99.977, 1.7, 1.84666),  # 1
        (51.0, 7.0, 1.671),
        (3209.345, 0.1, None),
        (31.351, 4.0, 1.7725),
        (35.4, d5, None),  # 5
        (-2379.422, 2.5, 1.7725),
        (10.357, 3.992, None),
        (18.202, 3.0, 1.78472),
        (33.249, d9, None),
        (0.0, d10, None),  # 10
        (14.73, 8.0, 1.5168),
        (-18.742, 1.0, None),
        (68.896, 2.868, 1.84666),
        (22.178, d14, None),  # 14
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
