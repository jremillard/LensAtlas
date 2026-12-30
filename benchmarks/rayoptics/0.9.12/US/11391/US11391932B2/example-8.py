"""Zoom lens, 19 elements, 5.11 to 153.22 mm, f/1.65 to 4.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.26  # no value depends on it

POSITIONS = {  # d8, d16, d17, d27, d30, d33
    1: (0.65, 42.61, 6.25, 8.44, 2.18, 5.382126),
    2: (34.11, 9.15, 1.83, 9.84, 5.2, 5.380254),
    3: (41.46, 1.8, 2.1, 2.59, 12.17, 5.364683),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (-0.284359, -1.71831e-05, -5.22903e-07, 9.41514e-09, -3.89442e-11),
    21: (0.0, 4.20313e-05, -5.69056e-07, 1.20174e-08, -5.57479e-11),
}  # fmt: skip


def rows(d8, d16, d17, d27, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (217.866, 1.47, 1.804),  # 1
        (42.798, 7.16, 1.43875),
        (-173.217, 0.15, None),
        (71.135, 1.33, 1.6968),
        (50.173, 4.64, 1.497),  # 5
        (-970.325, 0.15, None),
        (36.504, 5.48, 1.497),
        (10848.037, d8, None),
        (71.676, 0.73, 1.804),
        (8.753, 3.52, None),  # 10
        (-687.005, 0.55, 1.804),
        (19.289, 3.08, None),
        (-14.702, 0.55, 1.6968),
        (-31.854, 0.1, None),
        (31.397, 3.35, 1.85478),  # 15
        (-38.207, d16, None),
        (0.0, d17, None),
        (22.932, 1.37, 1.497),
        (38.261, 9.59, None),
        (36.729, 4.49, 1.58313),  # 20
        (-22.288, 0.55, None),
        (-21.07, 0.6, 1.74951),
        (41.308, 4.37, 1.497),
        (-26.538, 0.15, None),
        (22.444, 4.49, 1.497),  # 25
        (-16.225, 0.5, 1.6968),
        (-22.452, d27, None),
        (33.84, 0.85, 1.95906),
        (-328.347, 0.5, 1.91082),
        (7.117, d30, None),  # 30
        (10.849, 3.65, 1.60311),
        (-14.415, 0.5, 1.80518),
        (-21.267, d33, None),  # 33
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
