"""Zoom lens, 8 elements, 39.769 to 141.534 mm, f/5.17 to 15.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d16
    1: (9.0748, 7.301),
    2: (3.7535, 31.342),
    3: (0.95, 76.417),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    4: (0.0, -4.7932e-06, -1.5724e-07, 8.0268e-09, -1.2339e-10),
    10: (0.0, 0.00020724, -8.1876e-07, 2.5244e-08, 2.364e-09),
    11: (0.0, 0.00064048, -1.1422e-05, 1.3099e-07, -4.0209e-10),
    13: (3.2819, -0.00072041, 3.9678e-06, 9.7572e-08, -1.5487e-09),
    14: (0.0, -0.00029184, -1.4884e-06, 8.599e-08, -7.396e-10),
    15: (0.0, 2.4059e-06, 2.0338e-07, 1.7533e-08, -2.6156e-12),
}  # fmt: skip


def rows(d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-12.4545, 0.6, 1.788),  # 1
        (-21.6943, 0.2, None),
        (13.5496, 2.7, 1.497),
        (-11.9825, 0.0, None),
        (-11.925, 0.77, 1.618),  # 5
        (-19.0283, 3.0296, None),
        (0.0, 0.6, None),
        (36.2518, 0.777, 1.7725),
        (11.1903, 3.1091, 1.53996),
        (-101.216, d10, None),  # 10
        (-22.5859, 0.8372, 1.7859),
        (222.3871, 1.057, None),
        (29.4642, 3.6, 1.84666),
        (-105.1623, 3.8231, None),
        (-9.5833, 1.2, 1.7725),  # 15
        (-30.6791, d16, None),  # 16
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
