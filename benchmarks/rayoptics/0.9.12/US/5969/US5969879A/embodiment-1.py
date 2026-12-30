"""Zoom lens, 10 elements, 10.03 to 29.79 mm, f/2.77 to 2.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d10, d15, d18, d20
    1: (1.573, 15.183, 7.935, 5.784, 6.0),
    2: (10.41, 6.345, 6.078, 7.643, 6.0),
    3: (14.697, 2.058, 6.062, 7.668, 6.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-5.934884, -0.000114142, 2.99227e-07, 7.10609e-08, -1.53597e-09),
}  # fmt: skip


def rows(d5, d10, d15, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (63.16, 1.0, 1.847),  # 1
        (31.984, 5.18, 1.62),
        (-183.0, 0.1, None),
        (22.207, 3.5, 1.62),
        (49.495, d5, None),  # 5
        (144.0, 0.8, 1.757),
        (7.295, 3.53, None),
        (-36.452, 0.8, 1.487),
        (8.268, 2.8, 1.806),
        (38.807, d10, None),  # 10
        (0.0, 1.0, None),
        (21.945, 2.0, 1.773),
        (-13.27, 0.77, None),
        (-10.427, 0.8, 1.717),
        (-57.458, d15, None),  # 15
        (29.22, 1.6, 1.847),
        (12.68, 2.8, 1.589),
        (-15.335, d18, None),
        (0.0, 5.0, 1.517),
        (0.0, d20, None),  # 20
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
