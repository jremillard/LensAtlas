"""Zoom lens, 11 elements, 1 to 7.59 mm, f/2.05 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d17, d21
    1: (0.14, 2.25, 0.74, 0.55, 0.2450318),
    2: (1.44, 0.94, 0.31, 0.98, 0.2537274),
    3: (2.21, 0.18, 0.71, 0.58, 0.2271339),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.067762, -0.018094, -0.014784),
    17: (0.0, 0.033926, -0.016544, -0.13663),
    19: (0.0, 0.048186, 0.47864, -0.93176),
}  # fmt: skip


def rows(d5, d10, d13, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (7.1978, 0.1382, 1.80518),  # 1
        (2.573, 0.553, 1.51633),
        (-25.9102, 0.023, None),
        (2.8372, 0.4147, 1.804),
        (23.1073, d5, None),  # 5
        (-13.7908, 0.0768, 1.883),
        (0.8774, 0.2611, None),
        (-1.2666, 0.0768, 1.51823),
        (1.1383, 0.2688, 1.80518),
        (-13.6177, d10, None),  # 10
        (0.0, 0.15, None),
        (1.2741, 0.4762, 1.51633),
        (-19.129, d13, None),
        (1.7709, 0.0922, 1.84666),
        (0.9293, 0.023, None),  # 15
        (1.0077, 0.4608, 1.6228),
        (-4.0116, d17, None),
        (8.3832, 0.0768, 1.76182),
        (1.9874, 0.4608, None),
        (0.0, 0.8602, 1.51633),  # 20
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
