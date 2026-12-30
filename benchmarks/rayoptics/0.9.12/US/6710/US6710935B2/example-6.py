"""Zoom lens, 8 elements, 39 to 135.289 mm, f/5.7 to 13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (3.19, 11.38, 10.254049),
    2: (7.86, 5.61, 32.000964),
    3: (11.91, 1.8, 70.134854),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (0.0, 0.000110064, -1.82391e-05, 1.80608e-06, -7.24136e-08, 1.10909e-09),
    11: (0.0, 0.000231017, -1.92835e-05, 1.9698e-06, -8.1202e-08, 1.27666e-09),
    13: (0.0, 0.000150347, 3.14989e-07, -1.39892e-08, 3.07386e-10, 1.62652e-12),
    14: (0.0, 4.08616e-05, -9.78541e-08, -2.70206e-09, -3.20809e-10, 6.5641e-12),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-63.818, 1.1, 1.84666),  # 1
        (-114.092, 0.2, None),
        (26.229, 3.11, 1.497),
        (-76.625, d4, None),
        (-14.615, 1.0, 1.801),  # 5
        (42.069, 0.67, None),
        (16.567, 4.14, 1.60342),
        (-11.63, 1.04, 1.79952),
        (-34.852, 0.2, None),
        (76.502, 2.81, 1.58313),  # 10
        (-14.495, 1.0, None),
        (0.0, d12, None),
        (-34.667, 2.47, 1.58423),
        (-27.436, 3.82, None),
        (-9.2, 1.5, 1.741),  # 15
        (-38.103, d16, None),  # 16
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
