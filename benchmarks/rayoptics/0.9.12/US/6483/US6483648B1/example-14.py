"""Zoom lens, 12 elements, 14.36 to 140.5 mm, f/3.61 to 4.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.72  # no value depends on it

POSITIONS = {  # d5, d13, d16, d18, d23
    1: (0.9, 19.062, 1.926, 15.928, 36.325426),
    2: (20.817, 6.427, 10.865, 9.416, 51.558949),
    3: (35.0, 1.122, 35.04, 0.2, 54.452213),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 6.7898e-06, -9.2108e-09, 1.464e-10, 0.0),
    8: (0.0, -8.2805e-06, -5.3194e-08, -2.6611e-10, 1.0752e-12),
    15: (0.0, -3.4825e-05, -1.6376e-08, 2.1716e-10, -1.6667e-12),
    22: (0.0, -1.3153e-05, 2.2004e-09, -2.3448e-11, -3.2741e-14),
    23: (0.0, 8.3246e-06, -3.4485e-09, -4.3878e-11, 0.0),
}  # fmt: skip


def rows(d5, d13, d16, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (92.732, 1.0, 1.84666),  # 1
        (47.739, 8.3, 1.60311),
        (-488.337, 0.1, None),
        (42.637, 4.7, 1.497),
        (227.099, d5, None),  # 5
        (96.419, 0.85, 1.8044),
        (14.529, 5.956, None),
        (-26.923, 0.85, 1.56384),
        (39.191, 0.1, None),
        (24.863, 4.7, 1.84666),  # 10
        (-37.221, 1.721, None),
        (-20.88, 0.75, 1.7725),
        (49.565, d13, None),
        (0.0, 0.85, None),
        (21.783, 3.75, 1.48749),  # 15
        (-23.45, d16, None),
        (-38.194, 0.8, 1.7725),
        (221.672, d18, None),
        (41.619, 4.98, 1.497),
        (-20.464, 0.7, 1.72047),  # 20
        (187.998, 0.1, None),
        (47.492, 4.2, 1.60311),
        (-26.561, d23, None),  # 23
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
