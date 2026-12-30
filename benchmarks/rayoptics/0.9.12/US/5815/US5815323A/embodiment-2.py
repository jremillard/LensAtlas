"""Zoom lens, 14 elements, 5.97 to 56.4 mm, f/0.9 to 1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (0.9, 34.37, 3.09, 0.0),
    2: (22.12, 8.96, 7.28, 0.0),
    3: (33.67, 2.91, 1.78, 0.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    26: (0.0, -2.5802e-05, -2.2055e-08, -4.0327e-10, -1.885e-12),
}  # fmt: skip


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (119.686, 2.0, 1.80518),  # 1
        (47.086, 11.0, 1.60311),
        (-261.938, 0.1, None),
        (44.168, 5.83, 1.7725),
        (151.587, d5, None),  # 5
        (61.389, 1.5, 1.804),
        (14.495, 5.08, None),
        (-20.09, 1.5, 1.7725),
        (17.012, 3.7, 1.84666),
        (-521.517, d10, None),  # 10
        (-24.077, 1.5, 1.72916),
        (-143.563, d12, None),
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.8, None),  # 15
        (162.914, 5.8, 1.6968),
        (-25.889, 0.1, None),
        (33.448, 4.3, 1.48749),
        (13093.563, 3.36, None),
        (-23.722, 1.7, 1.84666),  # 20
        (-56.63, 7.59, None),
        (27.856, 5.76, 1.58913),
        (-125.505, 0.1, None),
        (17.183, 4.6, 1.48749),
        (30.732, 4.08, None),  # 25
        (18.621, 1.4, 1.84666),
        (10.088, 1.46, None),
        (17.558, 5.7, 1.6968),
        (-73.408, 5.73, None),
        (0.0, 5.7, 1.49782),  # 30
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
