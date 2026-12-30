"""Zoom lens, 7 elements, 39.897 to 114.0025 mm, f/5.77 to 12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d13
    1: (1.3, 13.1199, 11.3193),
    2: (3.1053, 8.9428, 22.3767),
    3: (4.7499, 6.5599, 31.0278),
    4: (6.4316, 4.629, 39.3686),
    5: (8.1998, 2.8716, 47.8661),
    6: (10.2648, 1.0, 57.6094),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.1752, 2.2259e-05, 8.0907e-07, -3.197e-08, 1.3268e-10),
    10: (-0.6305, 5.4725e-05, 1.6955e-06, -4.0319e-08, 1.895e-10),
    11: (7.3423, 2.4363e-05, 2.1095e-06, -4.2466e-08, 1.805e-10),
}  # fmt: skip


def rows(d3, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (21.9665, 2.8, 1.497),  # 1
        (-39.06, 0.8, 1.72825),
        (-88.242, d3, None),
        (-15.969, 0.8, 1.804),
        (40.09, 1.7, 1.62004),  # 5
        (-87.7678, 2.8, None),
        (0.0, 1.0, None),
        (28.5112, 2.0, 1.5145),
        (-13.4581, d9, None),
        (-53.0174, 2.1, 1.68649),  # 10
        (-27.0855, 4.1, None),
        (-9.8404, 1.0, 1.7725),
        (-54.2614, d13, None),  # 13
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
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
print(json.dumps(out))
