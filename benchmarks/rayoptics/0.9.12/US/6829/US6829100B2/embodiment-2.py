"""Zoom lens, 8 elements, 39 to 140 mm, f/5.8 to 12.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d10, d14
    1: (2.3, 3.3, 14.44, 9.099404),
    2: (9.5, 3.3, 6.96, 27.96741),
    3: (11.5, 1.5, 6.41, 35.49195),
    4: (15.5, 0.5, 5.07, 42.01677),
    5: (16.9, 0.5, 3.17, 57.67611),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 6.9652e-05, -1.2665e-07, 0.0),
    11: (0.0, 5.9835e-05, -9.289e-07, 1.0123e-08),
    12: (0.0, -2.0328e-05, -8.0651e-07, 0.0),
}  # fmt: skip


def rows(d4, d7, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-20.49, 1.2, 1.84666),  # 1
        (-30.306, 0.1, None),
        (36.119, 3.1, 1.48749),
        (-36.119, d4, None),
        (-31.225, 1.0, 1.883),  # 5
        (11.466, 2.68, 1.80518),
        (74.351, d7, None),
        (13.341, 1.93, 1.84666),
        (9.336, 4.2, 1.58636),
        (-25.111, d10, None),  # 10
        (43.284, 2.8, 1.58547),
        (-462.439, 5.11, None),
        (-9.944, 1.38, 1.72916),
        (-182.688, d14, None),  # 14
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
