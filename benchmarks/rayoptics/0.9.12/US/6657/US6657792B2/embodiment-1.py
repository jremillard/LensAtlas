"""Zoom lens, 8 elements, 39.28 to 200 mm, f/5.8 to 14.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d10, d14
    1: (2.5, 4.0, 13.88, 9.362782),
    2: (11.63, 4.0, 4.75, 39.76376),
    3: (11.72, 0.5, 8.16, 31.37986),
    4: (17.59, 0.5, 2.3, 86.5428),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 6.5922e-05, -2.0286e-07, 0.0),
    11: (0.0, 2.027e-05, -1.9872e-07, 9.7064e-09),
    12: (0.0, -7.9376e-05, 1.2147e-07, 0.0),
}  # fmt: skip


def rows(d4, d7, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-24.99, 1.5, 1.84666),  # 1
        (-40.187, 0.1, None),
        (29.998, 3.0, 1.48749),
        (-55.568, d4, None),
        (-31.413, 1.0, 1.883),  # 5
        (11.786, 2.78, 1.84666),
        (74.437, d7, None),
        (13.198, 1.2, 1.84666),
        (8.777, 5.59, 1.58636),
        (-25.902, d10, None),  # 10
        (33.087, 2.9, 1.58547),
        (286.686, 5.29, None),
        (-9.899, 1.5, 1.72916),
        (-1005.374, d14, None),  # 14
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
