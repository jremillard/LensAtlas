"""Zoom lens, 7 elements, 5.1 to 19.7 mm, f/2.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d13, d17
    1: (17.37, 3.79, 2.55, 0.5926),
    2: (8.57, 8.64, 1.99, 0.586672),
    3: (2.15, 19.52, 1.4, 0.560542),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -0.0012271, 4.9395e-05, -6.2497e-07, 0.0),
    4: (-1.0, -0.0013508, 5.1684e-05, -7.9935e-07, 4.0661e-10),
    7: (-1.0, -1.0773e-05, 8.5317e-06, -1.0729e-06, 0.0),
    8: (-1.0, 0.00014803, 1.2663e-05, -1.6805e-06, 0.0),
    12: (-1.0, -1.9371e-05, 4.367e-05, -1.864e-06, 3.7838e-08),
    13: (-1.0, 0.00012726, 3.0702e-05, -1.0506e-06, 1.8519e-08),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (37.577, 0.7, 1.7725),  # 1
        (6.955, 3.05, None),
        (92.459, 0.8, 1.54358),
        (25.183, 0.1, None),
        (16.569, 1.4, 1.92286),  # 5
        (35.468, d6, None),
        (6.225, 2.17, 1.525),
        (-15.76, 0.1, None),
        (6.469, 1.7, 1.7725),
        (-14.444, 1.0, 1.8061),  # 10
        (3.558, d11, None),
        (28.764, 2.0, 1.54358),
        (-13.721, d13, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.51, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, d17, None),  # 17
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
