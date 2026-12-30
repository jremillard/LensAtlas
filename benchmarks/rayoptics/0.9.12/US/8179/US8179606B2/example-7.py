"""Projection zoom lens, 15 elements, 1 to 2.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d11, d14, d16, d24, d28
    1: (0.735, 2.044, 0.133, 0.891, 0.022, -0.001717532),
    2: (0.291, 1.161, 1.091, 0.426, 0.856, -0.0122722),
    3: (0.204, 0.037, 1.548, 0.309, 1.728, -0.0279042),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    4: (108.20818, -0.00343308, 0.263749, -0.0122169, -0.311665, 0.154259, 0.151678, -0.0924327, -0.0826828, 0.0865208, -0.0256756),
    5: (1.35682, 0.00600775, 0.166413, 0.157693, -0.557363, 0.256234, 0.137658, -0.0237595, -0.104673, -0.018877, 0.0325966),
}  # fmt: skip


def rows(d7, d11, d14, d16, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (3.078, 0.094, 1.8081),  # 1
        (1.937, 0.085, 1.618),
        (1.249, 0.41, None),
        (15.748, 0.218, 1.491),
        (2.556, 0.449, None),  # 5
        (-2.586, 0.078, 1.497),
        (4.272, d7, None),
        (5.611, 0.286, 1.5955),
        (-4.593, 0.01, None),
        (4.582, 0.2, 1.6477),  # 10
        (-25.188, d11, None),
        (2.695, 0.189, 1.6034),
        (-2.42, 0.056, 1.8052),
        (-5.52, d14, None),
        (-2.592, 0.052, 1.5174),  # 15
        (2.896, d16, None),
        (6.718, 0.059, 1.8),
        (1.337, 0.382, 1.497),
        (-1.377, 0.042, None),
        (-1.105, 0.07, 1.834),  # 20
        (101.53, 0.327, 1.497),
        (-1.468, 0.009, None),
        (7.152, 0.433, 1.497),
        (-1.654, d24, None),
        (7.598, 0.147, 1.8052),  # 25
        (-25.045, 1.732, None),
        (0.0, 1.689, 1.5163),
        (0.0, d28, None),  # 28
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
