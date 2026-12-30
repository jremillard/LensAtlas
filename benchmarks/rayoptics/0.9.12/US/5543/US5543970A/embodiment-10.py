"""Zoom lens, 7 elements, 52.5 to 9.25 mm, f/2.24 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d17
    1: (31.304, 1.9, 7.0, 5.0, 10.964039),
    2: (14.487, 12.967, 3.302, 8.698, 10.965807),
    3: (2.0, 21.204, 6.638, 5.362, 10.966072),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, -0.00030807, -1.61e-06, -5.5189e-08),
    10: (0.0, -2.3193e-05, -1.0895e-07, -2.6703e-10),
    14: (0.0, -0.00013036, 2.1448e-08, 1.2126e-09),
}  # fmt: skip


def rows(d4, d8, d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (31.679, 1.5, 1.84666),  # 1
        (20.698, 1.3, None),
        (22.177, 5.1, 1.713),
        (-1146.973, d4, None),
        (-27.283, 1.1, 1.7725),  # 5
        (7.901, 3.3, None),
        (18.957, 1.9, 1.84666),
        (67.117, d8, None),
        (0.0, d9, None),
        (15.206, 5.2, 1.691),  # 10
        (-79.015, 4.4, None),
        (-32.176, 1.3, 1.84666),
        (28.137, 1.5, None),
        (23.931, 4.5, 1.60311),
        (-15.949, d15, None),  # 15
        (0.0, 5.0, 1.5168),
        (0.0, d17, None),  # 17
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
