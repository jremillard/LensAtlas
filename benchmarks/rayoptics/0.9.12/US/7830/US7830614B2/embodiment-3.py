"""Zoom lens, 7 elements, 5 to 20 mm, f/2.6 to 6.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.25  # no value depends on it

POSITIONS = {  # d6, d11, d13, d17
    1: (17.01, 4.0, 2.74, 0.590778),
    2: (7.31, 10.06, 2.28, 0.588221),
    3: (2.11, 21.62, 1.4, 0.58213),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -0.0012323, 4.8364e-05, -6.0286e-07, 0.0),
    4: (-1.0, -0.0013532, 5.2526e-05, -7.7701e-07, 5.6087e-10),
    7: (-1.0, 4.6934e-05, 1.1922e-05, -1.5609e-06, 0.0),
    8: (-1.0, 0.00011327, 1.1977e-05, -1.9142e-06, 0.0),
    12: (-1.0, -5.7587e-05, 5.38e-05, -1.6353e-06, 3.4332e-08),
    13: (-1.0, 0.00022116, 2.9557e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (47.394, 0.7, 1.804),  # 1
        (7.4, 3.38, None),
        (223.682, 0.8, 1.54358),
        (16.967, 0.1, None),
        (19.406, 1.4, 1.92286),  # 5
        (137.807, d6, None),
        (6.99, 2.1, 1.48749),
        (-15.633, 0.1, None),
        (5.387, 1.8, 1.757),
        (-9.999, 0.9, 1.8061),  # 10
        (3.47, d11, None),
        (20.574, 2.0, 1.54358),
        (-17.565, d13, None),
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
