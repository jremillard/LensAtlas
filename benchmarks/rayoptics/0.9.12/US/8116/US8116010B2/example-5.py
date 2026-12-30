"""Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d17
    1: (1.047, 0.145, -0.001103123),
    2: (0.923, 0.249, -0.001786471),
    3: (0.848, 0.319, -0.002794324),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-13.347, -0.137712, 1.28161, -1.27349, 0.30535, 0.0142085, 0.537595, -0.255331, 0.2847, -1.33861, 0.682328, 2.79358, -6.88018, 6.83997, -2.48574),
    2: (-0.33353, -0.0849687, 1.31848, 0.282931, -3.5351, 2.60009, 1.7275, -0.349918, -1.48867, 1.65313, -7.91038, 5.23875, -5.09785, 20.9584, -15.1156),
}  # fmt: skip


def rows(d4, d9, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-1.46, 0.204, 1.491),  # 1
        (-2.029, 0.246, None),
        (-5.485, 0.065, 1.4875),
        (0.995, d4, None),
        (2.11, 0.199, 1.7725),  # 5
        (-8.757, 0.574, None),
        (0.0, 1.18, None),
        (6.695, 0.128, 1.713),
        (-2.237, d9, None),
        (-1.301, 0.094, 1.8052),  # 10
        (3.167, 0.049, None),
        (-19.568, 0.366, 1.713),
        (-1.486, 0.167, None),
        (1.728, 0.277, 1.713),
        (-8.69, 0.599, None),  # 15
        (0.0, 1.269, 1.5163),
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
