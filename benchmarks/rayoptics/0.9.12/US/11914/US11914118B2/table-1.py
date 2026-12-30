"""Zoom lens, 7 elements, 11.4 to 27.6 mm, f/3.1 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.57  # no value depends on it

POSITIONS = {  # d7, d13, d17
    1: (8.8484, 3.7985, 2.9447),
    2: (0.75, 2.5816, 12.26),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (0.0, -0.0002318, -3.858e-05, 1.116e-07, 6.724e-09, 8.829e-09, 0.0, 0.0, 0.0, 0.0),
    5: (-0.7497077, 0.0001088, -5.257e-05, -3.403e-06, 2.387e-07, 1.48e-08, 0.0, 0.0, 0.0, 0.0),
    6: (0.22643401, -0.0007033, -3.116e-05, 2.592e-06, 2.092e-07, -1.462e-08, 0.0, 0.0, 0.0, 0.0),
    7: (0.22909475, -0.0009206, -7.86e-06, 2.234e-06, 4.594e-07, -3.355e-08, -6.324e-10, 0.0, 0.0, 0.0),
    8: (-0.0723638, -0.0005356, -1.862e-05, -2.904e-06, 2.957e-08, -3.62e-09, 0.0, 0.0, 0.0, 0.0),
    9: (-72.164313, -0.0006696, 1.432e-05, -8.81e-08, -2.624e-07, 1.655e-08, 0.0, 0.0, 0.0, 0.0),
    10: (99.0, -0.0006944, -3.961e-05, 4.269e-06, 2.046e-06, -1.996e-07, 0.0, 0.0, 0.0, 0.0),
    11: (-4.5366504, -5.881e-06, -9.421e-05, 2.891e-06, 2.606e-06, -1.997e-07, 0.0, 0.0, 0.0, 0.0),
    12: (-6.3081625, 0.0013, 1.864e-05, -6.161e-06, -6.197e-07, 2.713e-07, 0.0, 0.0, 0.0, 0.0),
    13: (-99.0, 0.002356, 0.000108, 9.053e-06, -5.744e-06, 7.258e-07, 1.639e-08, 0.0, 0.0, 0.0),
    14: (-24.032713, 0.0001635, 0.0008675, -0.00103, 0.0009098, -0.0005101, 0.0001773, -3.724e-05, 4.343e-06, -2.157e-07),
    15: (-13.171581, -0.004309, 0.003943, -0.004891, 0.003843, -0.001851, 0.0005508, -9.861e-05, 9.736e-06, -4.068e-07),
    16: (-74.023982, -0.02721, 0.01501, -0.01432, 0.0104, -0.004917, 0.001472, -0.0002684, 2.711e-05, -1.162e-06),
    17: (-8.669208, -0.01172, 0.004416, -0.003703, 0.002466, -0.001032, 0.0002686, -4.219e-05, 3.648e-06, -1.33e-07),
}  # fmt: skip


def rows(d7, d13, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.5, 1.717),  # 1
        (0.0, 2.5, 1.717),
        (0.0, 1.8, None),
        (-46.4043, 0.7, 1.544),
        (9.0421, 0.22, None),  # 5
        (8.84, 0.95, 1.651),
        (12.8335, d7, None),
        (5.4399, 1.6499, 1.497),
        (-24.9406, 1.4756, None),
        (108.7313, 1.1948, 1.544),  # 10
        (-7.9452, 0.083, None),
        (-8.4642, 1.35, 1.635),
        (-99.798, d13, None),
        (-9.4446, 2.05, 1.651),
        (-6.067, 0.4643, None),  # 15
        (-8.4886, 1.1654, 1.544),
        (11.5897, d17, None),
        (0.0, 0.11, 1.516),
        (0.0, 0.5927, None),  # 19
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
print(json.dumps(out))
