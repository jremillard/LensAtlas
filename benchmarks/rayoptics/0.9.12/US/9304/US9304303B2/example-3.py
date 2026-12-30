"""Zoom lens, 19 elements, 4.11 to 155.56 mm, f/3.49 to 5.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.21  # no value depends on it

POSITIONS = {  # d6, d14, d23, d27, d31
    1: (0.6, 27.558, 4.306, 3.62, 1.963963),
    2: (24.9, 8.872, 7.567, 19.23, 1.95846),
    3: (44.597, 0.669, 15.94, 26.452, 1.988683),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    13: (0.0, 0.00024145862, -1.6206578e-05, 2.942955e-07, -3.8337456e-09, 0.0, 0.0),
    14: (0.0, 0.00018468313, -1.4191523e-05, 2.883396e-07, -3.7574697e-09, 0.0, 0.0),
    16: (0.0192, -5.2487646e-05, 5.6575338e-07, -8.9428352e-08, 6.4262282e-09, -1.9917914e-10, 1.8959592e-12),
    22: (0.0, -0.00015637754, -9.5235497e-06, -4.3075007e-07, -2.4257873e-09, 0.0, 0.0),
    23: (0.0, 5.8414553e-05, -7.0845249e-06, -5.1658779e-07, 7.0563911e-09, 0.0, 0.0),
    28: (0.0, -0.0010576609, 6.8848314e-05, -3.8272657e-06, 5.6227484e-08, 0.0, 0.0),
    29: (0.0, -0.0014576869, 0.00010080345, -5.5396727e-06, 9.1297524e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (81.473, 1.2, 1.90366),  # 1
        (37.397, 0.01, 1.514),
        (37.397, 5.238, 1.497),
        (-275.854, 0.1, None),
        (34.764, 3.933, 1.62229),  # 5
        (164.571, d6, None),
        (51.438, 0.6, 1.90366),
        (8.019, 4.961, None),
        (-10.587, 0.5, 1.83481),
        (17.404, 0.01, 1.514),  # 10
        (17.404, 1.819, 1.94595),
        (-24.185, 0.695, None),
        (-22.894, 0.8, 1.6935),
        (-41.473, d14, None),
        (0.0, 1.0, None),  # 15
        (9.321, 3.474, 1.7433),
        (-15.333, 0.01, 1.514),
        (-15.333, 5.221, 1.834),
        (6.18, 0.01, 1.514),
        (6.18, 2.426, 1.58913),  # 20
        (82.678, 0.633, None),
        (17.586, 1.909, 1.58313),
        (67.777, d23, None),
        (13.648, 2.226, 1.57098),
        (-66.031, 0.01, 1.514),  # 25
        (-66.031, 0.624, 1.90366),
        (38.024, d27, None),
        (22.436, 1.812, 1.53048),
        (47.523, 1.675, None),
        (0.0, 1.1, 1.5168),  # 30
        (0.0, d31, None),  # 31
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
