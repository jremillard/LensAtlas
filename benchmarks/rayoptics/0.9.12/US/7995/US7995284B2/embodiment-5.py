"""Zoom lens, 12 elements, 5.2 to 19.4 mm, f/3.6 to 5.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d13, d17, d20
    1: (0.42, 5.83, 8.11, 1.2),
    2: (3.79, 2.45, 4.6, 4.71),
    3: (5.83, 0.42, 0.84, 8.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.901, -1.2047e-05, 9.4174e-07, -1.2204e-07, 3.474e-09),
    6: (-0.872, 0.0001006, 3.4153e-07, -1.3464e-07, 4.3709e-09),
    7: (0.0, 0.00058569, 1.0981e-06, -1.6744e-06, 1.0015e-07),
    8: (0.0, -0.00068168, 2.9119e-05, -5.7788e-06, 2.5139e-07),
    14: (0.309, -9.7309e-05, 7.2718e-05, -2.6299e-06, 8.5412e-07),
    15: (-1.828, 0.00030414, 7.6944e-05, -4.7384e-06, 1.1493e-06),
    18: (0.192, -0.00019239, 4.2909e-06, -7.7217e-08, 6.0381e-09),
    25: (52.877, 0.0016956, -8.4825e-05, -2.0444e-07, 0.0),
    26: (0.0, 0.0021921, -0.00013578, 3.1535e-07, 0.0),
}  # fmt: skip


def rows(d6, d13, d17, d20):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (39.941, 0.6, 1.9229),  # 1
        (9.453, 2.0, None),
        (0.0, 7.4, 1.9037),
        (0.0, 0.2, None),
        (9.619, 1.94, 1.6935),  # 5
        (-17.603, d6, None),
        (-50.0, 0.6, 1.8513),
        (5.181, 0.85, None),
        (-49.641, 0.4, 1.883),
        (7.076, 1.45, 1.8467),  # 10
        (-8.681, 0.3, None),
        (-5.454, 0.4, 1.883),
        (-59.741, d13, None),
        (10.498, 1.32, 1.5831),
        (-12.444, 0.18, None),  # 15
        (0.0, 1.3, None),
        (0.0, d17, None),
        (12.302, 2.0, 1.5831),
        (-5.5, 0.4, 1.7174),
        (-11.578, d20, None),  # 20
        (18.683, 0.4, 2.0006),
        (5.508, 1.45, None),
        (8.692, 1.5, 1.4875),
        (-32.08, 5.24, None),
        (-31.353, 1.5, 1.525),  # 25
        (-12.766, 3.0, None),
        (0.0, 0.5, 1.5567),
        (0.0, 0.6, None),  # 28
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
