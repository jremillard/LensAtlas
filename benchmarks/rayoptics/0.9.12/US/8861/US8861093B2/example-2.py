"""Zoom lens, 6 elements, 5.15 to 28 mm, f/3.5 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.26  # no value depends on it

POSITIONS = {  # d4, d10, d12
    1: (16.71, 3.94, 2.75),
    2: (3.87, 13.17, 2.32),
    3: (0.36, 25.8, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000193428, 4.6272e-06, -2.39825e-07, 3.89688e-09, -2.57932e-11),
    2: (0.0176121, 0.000159556, 1.56727e-05, -6.44288e-07, 1.96194e-08, -3.58599e-10),
    5: (1.01292, -0.000498722, 7.46824e-05, -3.05102e-06, -8.70046e-08, 0.0),
    6: (7.96479, 0.000628257, 9.22628e-05, -8.70775e-06, 0.0, 0.0),
    7: (-0.0194418, -7.50433e-05, -1.05487e-05, -6.37663e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-200.369, 0.7, 1.84954),  # 1
        (7.341, 1.88, None),
        (9.027, 1.45, 1.92286),
        (13.985, d4, None),
        (6.865, 1.26, 1.61881),  # 5
        (-40.897, 0.1, None),
        (7.42, 2.27, 1.83481),
        (-5.252, 0.34, 1.738),
        (3.812, 1.05, None),
        (0.0, d10, None),  # 10
        (49.186, 1.55, 1.713),
        (-20.077, d12, None),
        (0.0, 0.8, 1.51633),
        (0.0, 0.78, None),  # 14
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
