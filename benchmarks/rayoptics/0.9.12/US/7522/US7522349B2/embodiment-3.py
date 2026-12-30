"""Zoom lens, 9 elements, 4.4 to 20.9 mm, f/2.8 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

POSITIONS = {  # d3, d9, d14, d16, d20
    1: (0.8, 14.42, 4.03, 1.71, 0.798547),
    2: (8.96, 6.24, 11.54, 1.18, 0.785103),
    3: (12.91, 2.35, 17.04, 2.16, 0.780176),
}

ASPHERES = {  # surface: K, A4, A6, A8
    6: (0.0, 0.00015309, -1.1054e-06, 9.4152e-08),
    10: (0.0, -0.00063315, -6.8366e-06, -1.6779e-06),
    11: (0.0, 0.00012851, 7.3528e-07, -2.1394e-06),
    15: (0.0, -0.0002691, -1.5003e-06, 3.3645e-08),
}  # fmt: skip


def rows(d3, d9, d14, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (23.166, 0.7, 1.84666),  # 1
        (17.953, 2.74, 1.72916),
        (127.295, d3, None),
        (55.075, 1.0, 1.883),
        (5.634, 2.84, None),  # 5
        (-13.346, 1.0, 1.8044),
        (20.773, 0.32, None),
        (15.403, 2.09, 1.84666),
        (-23.963, d9, None),
        (6.266, 2.61, 1.58636),  # 10
        (-15.851, 0.1, None),
        (6.68, 1.41, 1.6968),
        (12.94, 0.8, 1.84666),
        (3.753, d14, None),
        (24.0, 2.34, 1.58636),  # 15
        (-11.228, d16, None),
        (0.0, 1.5, 1.51633),
        (0.0, 0.8, None),
        (0.0, 0.5, 1.51633),
        (0.0, d20, None),  # 20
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
