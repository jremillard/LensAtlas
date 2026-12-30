"""Zoom lens, 6 elements, 3.333 to 5.6108 mm, f/2.7966 to 3.6229. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d6, d7, d10, d14
    1: (0.85, 5.93345, 1.6733, 3.15718, 0.5),
    2: (3.9141, 2.86935, 0.96399, 3.86649, 0.5),
    3: (5.93345, 0.85, 0.0, 4.83048, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0015899, -6.1847e-06, 3.3333e-08, 6.2797e-09),
    3: (0.0, 0.0004761, 2.4854e-06, -8.9182e-08, 0.0),
    4: (0.0, 0.0015951, 7.7248e-05, -7.6218e-07, 0.0),
    6: (0.0, 0.00096206, 6.2865e-05, -7.8818e-07, 0.0),
    8: (0.0, -0.00095143, 3.9724e-05, -7.0827e-06, 0.0),
    10: (0.0, 0.0047104, 0.00022455, 7.5432e-05, 0.0),
}  # fmt: skip


def rows(d3, d6, d7, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-6.31, 3.5, 1.8061),  # 1
        (0.0, 4.0, 1.8061),
        (-9.81, d3, None),
        (-5.1, 0.7, 1.623),
        (4.08, 1.59, 1.744),  # 5
        (-49.37, d6, None),
        (0.0, d7, None),
        (3.72, 4.2, 1.6204),
        (-3.5, 1.62, 1.7552),
        (-24.79, d10, None),  # 10
        (0.0, 1.44, 1.5477),
        (0.0, 0.2, None),
        (0.0, 0.6, 1.5163),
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
