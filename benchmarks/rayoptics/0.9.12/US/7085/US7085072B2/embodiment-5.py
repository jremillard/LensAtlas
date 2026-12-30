"""Zoom lens, 6 elements, 3.333 to 6.5574 mm, f/2.8 to 3.4701. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d6, d12, d16
    1: (0.95034, 5.86637, 5.00517, 0.5),
    2: (1.99811, 2.48455, 7.33922, 0.5),
    3: (0.96841, 0.85, 10.00347, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00058839, 6.1279e-07, -8.9392e-09, 2.5293e-09),
    4: (0.0, -0.0007867, 0.00012664, -8.0838e-06, 0.0),
    6: (0.0, 0.00026892, 0.00010456, -6.2492e-06, 0.0),
    8: (0.0, -0.0002688, 1.3308e-05, -1.5466e-07, 0.0),
    10: (0.0, 0.0016666, 3.0893e-05, 3.5494e-06, 0.0),
    12: (0.0, -0.00014223, 3.5655e-06, -3.0753e-08, 0.0),
}  # fmt: skip


def rows(d3, d6, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-8.48, 3.5, 1.8061),  # 1
        (0.0, 3.5, 1.8061),
        (0.0, d3, None),
        (-6.24, 0.7, 1.4875),
        (4.48, 1.22, 1.7552),  # 5
        (12.64, d6, None),
        (0.0, 0.0, None),
        (5.46, 5.43, 1.6385),
        (-4.32, 0.7, 1.7552),
        (-133.95, 1.66, None),  # 10
        (8.88, 1.72, 1.4875),
        (-10.25, d12, None),
        (0.0, 1.44, 1.5477),
        (0.0, 0.2, None),
        (0.0, 0.6, 1.5163),  # 15
        (0.0, d16, None),  # 16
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
