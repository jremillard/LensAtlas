"""Projection zoom lens, 7 elements, 1 to 1.15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d9, d13, d15
    1: (0.319, 0.194, 0.6186984),
    2: (0.852, 0.082, 0.6182727),
    3: (1.083, 0.025, 0.6192432),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (61.4925, -0.0946053, 1.13206, -2.70634, 4.89244, -6.30854, 7.58144, -8.86194, 5.77195, 2.6311, -7.81862, 2.2471, 8.31555, -10.0432, 3.57015),
    2: (-2086.63, -0.104884, 0.746472, 0.153528, -7.52576, 21.0342, -16.1955, -17.9718, 32.2036, -23.0306, 63.9471, -100.117, 33.2538, 35.3683, -21.6887),
    10: (-0.01483, -0.0510584, 0.783006, -1.34809, 5.81564, -18.1151, 16.3214, 122.308, -385.029, 393.07, -352.001, 760.699, -74.846, -1741.87, 1394.17),
    11: (0.01067, 0.00389983, -0.190925, 6.35155, -46.4358, 216.948, -614.28, 817.104, 534.359, -3601.27, 4337.77, 544.42, -5681.96, 4798.99, -1304.85),
}  # fmt: skip


def rows(d9, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-7.886, 0.254, 1.491),  # 1
        (-11.973, 0.351, None),
        (-2.199, 0.063, 1.4875),
        (0.982, 1.485, None),
        (2.37, 0.217, 1.7432),  # 5
        (-6.335, 1.79, None),
        (12.9, 0.283, 1.6031),
        (-0.945, 0.11, 1.8467),
        (-2.373, d9, None),
        (-0.715, 0.249, 1.491),  # 10
        (-0.982, 0.025, None),
        (2.996, 0.329, 1.6204),
        (-2.367, d13, None),
        (0.0, 1.333, 1.5163),
        (0.0, d15, None),  # 15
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
