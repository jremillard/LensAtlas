"""Zoom lens, 12 elements, 16.4 to 43.7 mm, f/4 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d13, d16, d21
    1: (42.71, 2.47, 15.4, 37.0),
    2: (25.26, 5.94, 11.93, 41.9),
    3: (12.27, 11.0, 6.87, 49.15),
    4: (4.53, 15.87, 2.0, 58.95),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.0, -2.417e-05, -3.9618e-09, -1.3876e-10),
    17: (-1.0, -1.4656e-05, 1.0445e-09, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (36.221, 1.65, 1.77),  # 1
        (15.957, 9.57, None),
        (-1895.923, 2.2, 1.65),
        (26.869, 2.15, None),
        (41.167, 2.13, 1.52538),  # 5
        (33.886, 3.47, None),
        (80.11, 2.72, 1.80518),
        (-270.1, d8, None),
        (54.935, 2.66, 1.51244),
        (-47.097, 5.04, None),  # 10
        (32.917, 3.39, 1.48749),
        (-22.029, 1.3, 1.64529),
        (-86.817, d13, None),
        (-46.169, 2.19, 1.805),
        (-15.282, 1.2, 1.74779),  # 15
        (103.319, d16, None),
        (113.762, 3.78, 1.6017),
        (-28.977, 0.1, None),
        (-156.84, 1.2, 1.77924),
        (21.194, 5.3, 1.48749),  # 20
        (-47.996, d21, None),  # 21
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
