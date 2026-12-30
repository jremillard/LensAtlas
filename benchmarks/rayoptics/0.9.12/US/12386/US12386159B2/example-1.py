"""Zoom lens, 16 elements, 10.3 to 21.5 mm, f/4.58461 to 5.66887. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.52  # no value depends on it

POSITIONS = {  # d10, d16, d19, d21, d23, d28, d30
    1: (32.8753, 5.0342, 1.49446, 0.69387, 8.45918, 20.65256, 0.102043),
    2: (20.3228, 3.80869, 1.80677, 0.29529, 7.54262, 25.30779, 0.10497),
    3: (2.0, 2.76786, 3.48694, 2.00441, 5.2728, 36.31931, 0.1194),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.9056, -9.4e-06, -1.18e-08, 3.95e-11, 5.57e-13),
    4: (-26.413, -4.18e-06, 2.67e-08, 1.51e-10, -2.82e-13),
    25: (0.0, 6.81e-05, 4.87e-07, -4.55e-09, 5.03e-11),
}  # fmt: skip


def rows(d10, d16, d19, d21, d23, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (66.0078, 2.4, 1.7725),  # 1
        (17.8896, 0.2, 1.56093),
        (13.0203, 10.39, None),
        (69.5573, 0.2, 1.55389),
        (74.5519, 1.5, 1.7725),  # 5
        (25.3147, 4.66, None),
        (120.0, 1.3, 1.7725),
        (31.6192, 3.48, None),
        (32.2527, 4.63, 1.71736),
        (-749.923, d10, None),  # 10
        (16.9525, 2.04, 1.72825),
        (55.8636, 0.8, 1.91082),
        (12.8077, 1.51, None),
        (14.4747, 2.31, 1.5168),
        (-90.0426, 1.86, None),  # 15
        (0.0, d16, None),
        (23.0619, 2.94, 1.53172),
        (-15.5169, 0.9, 1.90366),
        (-26.4746, d19, None),
        (-831.453, 0.8, 1.91082),  # 20
        (25.1602, d21, None),
        (16.4236, 1.61, 1.5168),
        (30.0899, d23, None),
        (-59.9852, 1.35, 1.5311),
        (-33.4579, 0.5, None),  # 25
        (78.9399, 0.8, 1.91082),
        (19.5552, 4.48, 1.48749),
        (-44.7036, d28, None),
        (0.0, 2.0, 1.5168),
        (0.0, d30, None),  # 30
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
