"""Zoom lens, 16 elements, 28.9 to 102 mm, f/4.5 to 7.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d26, d31
    1: (1.5, 15.852, 9.046997),
    2: (16.298, 7.073, 33.491055),
    3: (22.421, 1.53, 80.521762),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    29: (0.0, 3.0618e-05, 1.0777e-07, -1.8514e-10, 2.0423e-12),
}  # fmt: skip


def rows(d10, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (160.7804, 1.2, 1.741),  # 1
        (34.8076, 6.985, None),
        (38.8887, 3.3406, 1.53172),
        (142.769, 1.75, None),
        (-194.624, 1.0, 1.834),  # 5
        (38.0459, 0.352, None),
        (43.6383, 3.4187, 1.65844),
        (-730.7292, 0.15, None),
        (32.2002, 5.246, 1.51823),
        (-96.2536, d10, None),  # 10
        (-498.711, 1.0, 1.7859),
        (15.084, 0.841, None),
        (24.163, 2.764, 1.7847),
        (-102.9802, 3.912, None),
        (-14.3361, 1.11, 1.6583),  # 15
        (-16.3753, 4.961, None),
        (0.0, 3.6, None),
        (-79.9489, 2.13, 1.6668),
        (-51.9241, 0.5, None),
        (-555.586, 3.049, 1.51454),  # 20
        (-26.8298, 0.12, None),
        (103.1734, 0.65, 1.80518),
        (17.2071, 5.415, 1.60729),
        (-26.0457, 1.25, None),
        (-21.6894, 0.878, 1.7725),  # 25
        (-22.7792, d26, None),
        (-54.887, 3.317, 1.78472),
        (-22.2644, 2.497, None),
        (-15.6872, 0.36, 1.52492),
        (-16.8658, 1.32, 1.7725),  # 30
        (62.576, d31, None),  # 31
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
