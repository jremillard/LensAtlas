"""Projection zoom lens, 19 elements, 7.5 to 7.54 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.37  # no value depends on it

POSITIONS = {  # d2, d6, d12
    1: (14.141, 27.024, 30.2),
    2: (14.437, 27.133, 29.795),
    3: (13.778, 26.881, 30.706),
}

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-78.46, 0.00301266, 7.39384e-05, 1.16636e-06, -5.17651e-08, 4.44302e-10, 4.61146e-12, -2.37077e-14, -3.93261e-16, -2.73498e-18, -1.87328e-20, 3.19841e-22, 9.07337e-24, 1.34747e-25, -2.67359e-28, -3.28912e-30, -2.63248e-31, -3.60564e-33, -4.14378e-35, -3.68416e-38),
    2: (2.0, 0.00722734, 0.000194198, -6.16629e-07, -4.56501e-08, -6.03855e-10, -1.27369e-11, -1.18936e-13, -3.43785e-16, 2.52246e-17, 9.21791e-19, 2.32436e-20, 4.94523e-22, 8.17439e-24, 1.03349e-25, 3.88156e-28, -2.89196e-29, -1.50445e-30, -3.98582e-32, 0.0),
    23: (45.632, 0.0, 0.0, -2.85145e-07, 0.0, -2.51912e-09, 0.0, -1.6122e-13, 0.0, 3.29195e-16, 0.0, -4.05001e-20, 0.0, -1.59994e-22, 0.0, 1.32231e-26, 0.0, 3.14419e-29, 0.0, 0.0),
    24: (-1.265, 0.0, 0.0, 2.43467e-06, 0.0, -3.39171e-09, 0.0, 2.00384e-13, 0.0, 3.28204e-16, 0.0, -8.08418e-20, 0.0, -1.59605e-22, 0.0, -1.61561e-26, 0.0, 3.24131e-29, 0.0, 0.0),
    27: (-1.119, 0.0, 0.0, 1.40148e-05, 0.0, -7.6365e-09, 0.0, 8.4982e-12, 0.0, 1.81215e-15, 0.0, -1.10419e-18, 0.0, 2.34426e-22, 0.0, -4.79633e-24, 0.0, -1.34761e-28, 0.0, 0.0),
    28: (-0.221, 0.0, 0.0, 1.1663e-05, 0.0, -8.01571e-09, 0.0, 4.47664e-12, 0.0, 1.14718e-14, 0.0, 2.25357e-19, 0.0, 1.31341e-21, 0.0, -4.00975e-23, 0.0, 1.95307e-26, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d6, d12):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (-89.161, 5.5, 1.5094),  # 1
        (109.733, d2, None),
        (79.94, 3.5, 1.83481),
        (25.736, 12.019, None),
        (49.643, 3.2, 1.83481),  # 5
        (26.264, d6, None),
        (-27.526, 3.2, 1.83481),
        (-126.895, 7.182, None),
        (-78.505, 10.72, 1.85478),
        (-40.792, 0.2, None),  # 10
        (138.567, 9.28, 1.7725),
        (-104.935, d12, None),
        (0.0, 30.05, None),
        (38.262, 9.22, 1.497),
        (-176.384, 3.616, None),  # 15
        (74.085, 1.83, 1.80518),
        (28.764, 1.268, None),
        (30.423, 13.95, 1.437),
        (-30.869, 1.4, 1.90366),
        (44.674, 23.146, 1.437),  # 20
        (-40.694, 15.371, None),
        (0.0, 5.454, None),
        (263.035, 12.0, 1.58573),
        (-62.45, 78.11, None),
        (218.2, 8.53, 1.92286),  # 25
        (-213.87, 69.77, None),
        (36.498, 3.8, 1.5094),
        (26.569, 40.938, None),
        (49.75, 8.28, 1.43875),
        (-77.05, 8.806, None),  # 30
        (71.28, 4.56, 1.43875),
        (-181.816, 1.5, None),
        (-74.665, 1.7, 1.72825),
        (47.805, 1.892, None),
        (115.729, 4.08, 1.8061),  # 35
        (-111.922, 54.808, None),
        (130.717, 5.98, 1.92286),
        (-111.912, 10.0, None),
        (0.0, 40.0, 1.51633),
        (0.0, 8.793, None),  # 40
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
                coefs=[0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
out["f_rear"] = None  # this program cannot calculate it
print(json.dumps(out))
