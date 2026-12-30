"""Zoom lens, 30 elements, 8.1 to 1169.92 mm, f/1.76 to 6.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33
EPD = 0.41  # no value depends on it

POSITIONS = {  # d12, d17, d21, d27, d32
    1: (3.85, 0.99, 299.35, 8.67, 2.88),
    2: (183.66, 1.95, 86.05, 3.73, 40.36),
    3: (196.76, 2.02, 2.99, 6.93, 107.05),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    13: (-1.156, 2.47197e-07, 2.06167e-06, -3.95002e-08, 2.37163e-08, -5.93337e-09, 7.71464e-10, -5.68527e-11, 2.13881e-12, -4.22622e-15, -3.64738e-15, 1.87969e-16, -4.78375e-18, 6.37161e-20, -3.3902e-22),
    23: (-1.99999, -1.09998e-07, 3.67612e-07, -2.77004e-09, 2.05049e-10, -9.40643e-12, 2.53553e-13, -3.75874e-15, -2.4994e-17, 4.92123e-18, -1.58306e-19, 1.91359e-21, -1.48454e-23, 4.34738e-25, -5.38308e-27),
    31: (-1.30139, -9.50776e-07, 1.82753e-07, -8.91812e-08, 1.28586e-08, -1.10762e-09, 5.44389e-11, -1.24702e-12, -6.62904e-15, 8.66524e-16, 3.45636e-18, -1.18162e-18, 3.39906e-20, -4.17343e-22, 1.9499e-24),
}  # fmt: skip


def rows(d12, d17, d21, d27, d32):
    """Surfaces 1 to 58: radius (0 is flat), thickness, index."""
    return [
        (-2209.695, 6.0, 1.83481),  # 1
        (341.889, 1.5, None),
        (339.919, 24.4, 1.43387),
        (-889.124, 0.2, None),
        (559.308, 14.37, 1.43387),  # 5
        (-1638.781, 24.63, None),
        (382.453, 17.03, 1.43387),
        (-4097.047, 0.25, None),
        (294.905, 18.08, 1.43387),
        (4765.116, 1.6, None),  # 10
        (191.673, 15.16, 1.43387),
        (419.037, d12, None),
        (-289.959, 2.2, 2.0033),
        (37.66, 10.53, None),
        (-55.227, 1.45, 1.8061),  # 15
        (45.332, 6.03, 1.89286),
        (-840.505, d17, None),
        (-526.771, 5.06, 1.89286),
        (-49.365, 3.33, None),
        (-38.563, 2.0, 1.83481),  # 20
        (-141.38, d21, None),
        (120.942, 10.34, 1.788),
        (-694.9, 2.79, None),
        (121.227, 16.19, 1.43875),
        (-150.56, 0.48, None),  # 25
        (179.392, 2.5, 1.85478),
        (74.396, d27, None),
        (90.094, 13.43, 1.497),
        (-300.995, 2.6, 1.84666),
        (6830.305, 0.2, None),  # 30
        (290.609, 6.9, 1.53775),
        (-225.074, d32, None),
        (0.0, 3.22, None),
        (-1087.04, 1.4, 1.883),
        (41.815, 0.71, None),  # 35
        (34.073, 4.37, 1.8081),
        (95.174, 4.66, None),
        (-63.843, 1.5, 1.883),
        (-203.028, 8.14, None),
        (-128.165, 1.5, 1.8919),  # 40
        (42.391, 5.22, 1.84666),
        (-164.006, 3.28, None),
        (-44.925, 1.5, 1.883),
        (133.399, 8.33, 1.51742),
        (-29.39, 10.79, None),  # 45
        (82.663, 4.8, 1.53172),
        (-94.767, 1.4, None),
        (-89.2, 1.5, 1.8919),
        (34.307, 8.58, 1.48749),
        (-69.136, 0.2, None),  # 50
        (125.204, 7.61, 1.51633),
        (-32.816, 1.5, 1.883),
        (-93.692, 0.2, None),
        (89.512, 6.6, 1.54814),
        (-46.999, 10.0, None),  # 55
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 13.0, None),  # 58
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
