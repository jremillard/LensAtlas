"""Zoom lens, 9 elements, 18.2 to 44 mm, f/3.6 to 5.32. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.91  # no value depends on it

POSITIONS = {  # d6, d8, d14, d16, d18
    1: (44.97, 1.0, 1.5, 11.26, 19.77),
    2: (27.86, 1.07, 2.04, 8.41, 24.93),
    3: (4.75, 1.32, 3.71, 3.39, 38.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, 3.4776e-05, -2.9562e-09, 2.636e-09, -2.9532e-11, 1.1023e-13),
}  # fmt: skip


def rows(d6, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (42.192, 2.0, 1.83481),  # 1
        (20.779, 8.32, None),
        (392.86, 1.1, 1.7725),
        (31.282, 2.59, None),
        (29.503, 3.38, 1.84666),  # 5
        (62.162, d6, None),
        (21.91, 5.14, 1.6968),
        (-128.457, d8, None),
        (0.0, 1.0, None),
        (26.166, 1.23, 1.72916),  # 10
        (39.285, 0.12, None),
        (19.423, 2.11, 1.51633),
        (-31.921, 0.8, 1.84666),
        (66.357, d14, None),
        (143.428, 0.7, 1.51633),  # 15
        (13.723, d16, None),
        (-186.017, 3.0, 1.69895),
        (-49.357, d18, None),  # 18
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
