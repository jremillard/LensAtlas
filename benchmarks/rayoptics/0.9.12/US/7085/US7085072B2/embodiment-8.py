"""Zoom lens, 7 elements, 3.333 to 7.3516 mm, f/2.8 to 4.3128. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d7, d13, d15, d19
    1: (1.17677, 5.62503, 2.04722, 0.85, 0.5),
    2: (2.15103, 2.28536, 4.39828, 0.86436, 0.5),
    3: (0.7119, 0.85, 7.24757, 0.88956, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00023347, -1.3484e-07, 1.6555e-07),
    4: (0.0, 0.0030497, -0.00012895, 3.702e-06),
    7: (0.0, 0.00034589, -6.3116e-05, -2.0139e-06),
    9: (0.0, -0.00090134, -3.0104e-05, 2.6988e-07),
    13: (0.0, 0.0030206, 9.5433e-05, 1.7108e-05),
    15: (0.0, 0.0015012, -5.2996e-05, 1.5048e-06),
}  # fmt: skip


def rows(d3, d7, d13, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-10.45, 3.5, 1.8061),  # 1
        (0.0, 3.5, 1.8061),
        (0.0, d3, None),
        (-4.35, 0.85, 1.5317),
        (5.19, 0.2, None),  # 5
        (7.27, 1.46, 1.7552),
        (-18.95, d7, None),
        (0.0, 0.0, None),
        (5.13, 2.48, 1.6204),
        (-10.99, 0.1, None),  # 10
        (7.19, 1.49, 1.6204),
        (-6.76, 0.85, 1.7552),
        (5.38, d13, None),
        (-27.68, 3.12, 1.6204),
        (-5.66, d15, None),  # 15
        (0.0, 1.44, 1.5477),
        (0.0, 0.2, None),
        (0.0, 0.6, 1.5163),
        (0.0, d19, None),  # 19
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
