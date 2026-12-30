"""Zoom lens, 13 elements, 14.73 to 69.71 mm, f/2.88 to 4.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.74  # no value depends on it

POSITIONS = {  # d2, d9, d14, d17, d19, d25
    1: (1.0, 41.12, 4.243, 4.647, 4.556, 2.5),
    2: (21.962, 14.134, 4.949, 3.942, 8.026, 10.508),
    3: (52.715, 1.0, 7.39, 1.5, 13.707, 21.754),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 9.455e-06, -1.52e-08, 1.95e-11, -1.38e-14),
    10: (0.0, -2.379e-05, -2.911e-08, -1.48e-11, -3.23e-13),
    11: (0.0, 1.668e-05, -1.816e-09, 3.62e-11, 0.0),
    18: (0.0, 2.362e-05, 7.53e-08, 8.09e-10, -4.7e-12),
}  # fmt: skip


def rows(d2, d9, d14, d17, d19, d25):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (79.293, 5.384, 1.4875),  # 1
        (22777.974, d2, None),
        (606.965, 0.2, 1.5361),
        (147.526, 1.5, 1.835),
        (19.773, 7.766, None),  # 5
        (47107.787, 1.1, 1.835),
        (34.902, 3.657, None),
        (49.228, 3.258, 1.9229),
        (805.396, d9, None),
        (16.118, 4.157, 1.5831),  # 10
        (-62.255, 3.443, None),
        (0.0, 3.0, None),
        (28.928, 0.9, 1.9229),
        (14.588, d14, None),
        (25.65, 4.511, 1.497),  # 15
        (-10.988, 0.9, 1.7292),
        (-19.579, d17, None),
        (-199.771, 1.6, 1.5831),
        (184.409, d19, None),
        (-12.9, 1.0, 1.834),  # 20
        (89.461, 0.703, None),
        (1121.947, 3.379, 1.5814),
        (-23.344, 0.2, None),
        (50.317, 2.956, 1.9229),
        (-147.936, d25, None),  # 25
        (0.0, 1.2, 1.5168),
        (0.0, 1.62, 1.5523),
        (0.0, 1.0, None),
        (0.0, 0.5, 1.5567),
        (0.0, 1.0, None),  # 30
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
