"""Zoom lens, 14 elements, 16.3 to 43.7 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d15, d18, d24
    1: (55.54, 2.35, 15.4, 37.2),
    2: (32.6, 5.33, 12.42, 41.84),
    3: (15.6, 10.05, 7.69, 47.79),
    4: (5.0, 15.45, 2.3, 55.44),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-1.0, -1.734e-05, -2.7573e-09, -5.6998e-11),
    19: (-1.0, -1.0443e-05, 1.6453e-09, 0.0),
}  # fmt: skip


def rows(d8, d15, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (61.603, 1.6, 1.6968),  # 1
        (18.301, 9.2, None),
        (115.695, 1.5, 1.713),
        (31.88, 3.86, None),
        (55.465, 2.2, 1.52538),  # 5
        (43.39, 5.56, None),
        (561.84, 2.65, 1.84666),
        (-118.851, d8, None),
        (125.769, 2.07, 1.48749),
        (-335.866, 0.2, None),  # 10
        (60.094, 3.65, 1.497),
        (-60.094, 0.4, None),
        (38.011, 5.93, 1.48749),
        (-29.48, 1.3, 1.6727),
        (-144.045, d15, None),  # 15
        (-60.055, 3.05, 1.80518),
        (-16.694, 1.2, 1.762),
        (74.773, d18, None),
        (-1915.812, 0.1, 1.52972),
        (-1915.812, 4.76, 1.58913),  # 20
        (-31.027, 0.1, None),
        (236.582, 1.3, 1.8061),
        (19.571, 5.88, 1.48749),
        (-56.464, d24, None),  # 24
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
