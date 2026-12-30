"""Zoom lens, 5 elements, 6.5 to 21 mm, f/3.37 to 6.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (9.8452, 10.35216, 1.779691),
    2: (4.18087, 15.35216, 1.779852),
    3: (0.28477, 26.46327, 1.780403),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8199, 1.755e-05, -3.2348e-06, -3.8391e-07, 2.2631e-08),
    5: (-0.7746, -3.0393e-06, 1.4038e-06, -7.3224e-08, 1e-16),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-112.3306, 0.8, 1.8061),  # 1
        (4.2371, 1.7, None),
        (8.5683, 1.6, 1.80809),
        (28.7483, d4, None),
        (5.389, 1.8, 1.6097),  # 5
        (19.7297, 1.2458, None),
        (13.9576, 1.0, 1.84666),
        (5.4653, 0.24, None),
        (10.3653, 2.4, 1.618),
        (-10.7596, d10, None),  # 10
        (0.0, 0.4, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.5, 1.51633),
        (0.0, d14, None),  # 14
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
