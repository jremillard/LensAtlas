"""Zoom lens, 7 elements, 5 to 20.04 mm, f/2.6 to 6.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d13, d17
    1: (17.02, 4.17, 2.43, 0.587966),
    2: (7.06, 9.83, 2.09, 0.589322),
    3: (1.83, 20.87, 1.2, 0.589927),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -0.0012295, 4.8935e-05, -6.0367e-07, 0.0),
    4: (-1.0, -0.0013418, 5.2036e-05, -7.6764e-07, 9.22e-10),
    7: (-1.0, 1.3222e-05, 1.3088e-05, -1.2846e-06, 0.0),
    8: (-1.0, 0.00012167, 1.4282e-05, -1.5874e-06, 0.0),
    12: (-1.0, -8.4756e-05, 4.8311e-05, -4.4751e-07, 0.0),
    13: (-1.0, 0.00024053, 3.4834e-05, 8.0658e-07, -3.2142e-08),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (62.312, 0.7, 1.7725),  # 1
        (7.598, 3.38, None),
        (73.041, 0.8, 1.54358),
        (20.704, 0.1, None),
        (18.876, 1.4, 1.92286),  # 5
        (50.96, d6, None),
        (6.688, 2.1, 1.497),
        (-15.776, 0.1, None),
        (5.62, 1.8, 1.757),
        (-14.18, 0.9, 1.8061),  # 10
        (3.484, d11, None),
        (33.208, 2.0, 1.54358),
        (-11.311, d13, None),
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
