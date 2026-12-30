"""Zoom lens, 8 elements, 4.33 to 10.28 mm, f/2.71 to 4.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.22  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (11.68, 1.44, 3.044, 0.9992263),
    2: (5.48, 4.85, 2.873, 0.9983239),
    3: (1.4, 10.18, 2.528, 0.9975021),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (0.0, -0.00142635, -6.33122e-05, 2.18856e-06, -1.81517e-07, -1.54734e-08, 5.3851e-10, 7.16118e-11, -4.28124e-12),
    8: (0.0, -0.000271616, -1.37281e-05, 2.07664e-06, -1.81165e-07, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.000917882, 5.21195e-05, -1.0541e-06, 3.21835e-07, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -0.000269023, 3.06885e-05, -2.70949e-06, 9.2438e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (42.748, 1.0, 1.7725),  # 1
        (7.443, 0.89, None),
        (13.728, 1.0, 1.7433),
        (4.394, 1.5, None),
        (8.857, 2.0, 1.72825),  # 5
        (0.0, d6, None),
        (0.0, 1.0, None),
        (5.337, 2.41, 1.744),
        (-198.17, 0.52, None),
        (-42.607, 0.88, 1.80518),  # 10
        (4.924, 0.21, None),
        (6.33, 2.51, 1.5168),
        (-12.154, d13, None),
        (13.923, 1.68, 1.48749),
        (-117.275, d15, None),  # 15
        (0.0, 3.25, 1.5168),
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
