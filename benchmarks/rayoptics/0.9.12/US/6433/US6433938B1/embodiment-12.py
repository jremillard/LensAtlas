"""Zoom lens, 12 elements, 28.97 to 135.291 mm, f/4.92 to 7.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d24
    1: (0.9, 18.314, 10.37, 37.851258),
    2: (15.825, 8.014, 4.353, 59.182873),
    3: (35.41, 1.069, 1.439, 74.287526),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (0.0, -2.8223e-05, -1.0444e-07, 7.2762e-10, -4.0745e-12),
}  # fmt: skip


def rows(d5, d13, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (214.871, 2.7, 1.80518),  # 1
        (65.661, 6.55, 1.48749),
        (-195.522, 0.2, None),
        (47.433, 4.75, 1.65844),
        (160.735, d5, None),  # 5
        (348.794, 1.6, 1.7725),
        (16.32, 4.176, None),
        (-64.926, 1.55, 1.72916),
        (32.049, 0.2, None),
        (25.457, 3.45, 1.84666),  # 10
        (-157.386, 0.9, None),
        (-36.496, 1.35, 1.7725),
        (-124.523, d13, None),
        (0.0, 1.0, None),
        (41.115, 2.8, 1.48749),  # 15
        (-48.637, 0.2, None),
        (27.28, 2.8, 1.48749),
        (-2484.952, 3.452, None),
        (-37.485, 1.54, 1.80809),
        (-613.074, d20, None),  # 20
        (32.893, 4.9, 1.51633),
        (-44.37, 7.113, None),
        (2810.285, 1.7, 1.75512),
        (56.573, d24, None),  # 24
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
