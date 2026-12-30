"""Zoom lens, 11 elements, 29.1 to 131.0002 mm, f/3.975 to 7.688. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d12, d16, d20
    1: (31.05, 25.53, 1.0, 4.1071, 38.426727),
    2: (15.9894, 8.3492, 1.8956, 3.7244, 69.530318),
    3: (11.7, 1.0, 3.2715, 1.851, 110.134761),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 4.1871e-06, -8.2676e-09, 3.2863e-12, -1.0949e-15, 0.0),
    3: (0.0, -3.5604e-06, 1.5475e-08, -2.0127e-11, 1.2931e-14, 0.0),
    11: (0.0, 2.9853e-06, 5.2472e-09, -1.1733e-10, 1.4765e-13, 0.0),
    18: (0.0, 4.0187e-05, 1.7033e-07, -9.9266e-10, 1.9035e-11, -5.1569e-14),
}  # fmt: skip


def rows(d4, d7, d12, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (97.2831, 6.3, 1.60562),  # 1
        (-362.7597, 0.12, None),
        (-1281.9831, 1.7, 1.7725),
        (24.9675, d4, None),
        (30.6187, 8.15, 1.6668),  # 5
        (-41.0492, 1.7, 1.7725),
        (34.6861, d7, None),
        (30.1586, 1.5, 1.80518),
        (14.851, 6.5, 1.755),
        (446.4137, 0.15, None),  # 10
        (19.8867, 4.7, 1.497),
        (-81.2541, d12, None),
        (0.0, 1.1, None),
        (-62.3441, 3.5, 1.84666),
        (-14.0392, 1.44, 1.801),  # 15
        (25.2328, d16, None),
        (46.0269, 1.5, 1.741),
        (57.492, 0.15, None),
        (16.9664, 1.6, 1.48749),
        (19.9389, d20, None),  # 20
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
