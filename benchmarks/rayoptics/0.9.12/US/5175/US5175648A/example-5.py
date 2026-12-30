"""Zoom lens, 10 elements, 29.08 to 68.23 mm, f/3.28 to 6.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d19
    1: (9.38, 7.7, 9.64),
    2: (4.93, 4.78, 21.11),
    3: (0.6, 3.2, 36.65),
}

ASPHERES = {  # surface: K, A4, A6
    10: (8.14291, 3.56765e-05, 2.18286e-07),
    14: (-0.469015, 5.85236e-05, 4.36953e-07),
}  # fmt: skip


def rows(d6, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-52.067, 1.0, 1.7725),  # 1
        (54.493, 0.2, None),
        (28.512, 1.0, 1.8061),
        (15.399, 2.05, None),
        (19.494, 5.0, 1.6727),  # 5
        (100.245, d6, None),
        (21.667, 3.5, 1.51633),
        (-114.373, 0.3, None),
        (27.197, 1.5, 1.492),
        (32.606, 1.0, None),  # 10
        (73.592, 1.93, 1.72825),
        (15.834, 6.62, 1.51633),
        (-18.405, d13, None),
        (-34.369, 1.5, 1.492),
        (-38.834, 1.0, None),  # 15
        (-477.751, 5.5, 1.76182),
        (-34.486, 3.4, None),
        (-11.326, 1.2, 1.804),
        (-4438.286, d19, None),  # 19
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
