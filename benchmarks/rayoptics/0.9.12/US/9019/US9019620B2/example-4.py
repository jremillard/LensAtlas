"""Zoom lens, 16 elements, 11.201 to 22.497 mm, f/3.58 to 4.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.56  # no value depends on it

POSITIONS = {  # d8, d21, d23, d27
    1: (29.079, 1.5, 5.955, 14.793326),
    2: (12.314, 2.781, 4.674, 18.723742),
    3: (4.033, 3.852, 3.603, 22.633639),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0001007, -5.3091e-07, 7.4399e-10, 3.1551e-12, -8.8165e-15),
    4: (0.0, 9.0554e-05, -2.9676e-07, -6.2614e-09, 4.7123e-11, -1.1522e-13),
    20: (0.0, -0.00012478, 2.5143e-07, -5.681e-09, 4.4664e-11, 0.0),
    21: (0.0, 9.1867e-05, -7.4947e-08, -6.1973e-09, 8.242e-11, 0.0),
}  # fmt: skip


def rows(d8, d21, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (52.539, 2.3, 1.7725),  # 1
        (17.432, 5.89, None),
        (32.865, 1.7, 1.8086),
        (15.437, 10.299, None),
        (22.225, 7.936, 1.68893),  # 5
        (-35.714, 0.01, 1.514),
        (-35.714, 1.3, 1.83481),
        (35.377, d8, None),
        (0.0, 2.414, None),
        (25.549, 2.082, 1.84666),  # 10
        (-874.195, 3.34, None),
        (-86.388, 0.6, 1.76182),
        (37.715, 0.341, None),
        (14.538, 3.31, 1.497),
        (-20.775, 1.236, None),  # 15
        (-14.409, 0.6, 1.8061),
        (24.697, 0.01, 1.514),
        (24.697, 2.164, 1.497),
        (-45.395, 0.437, None),
        (16.778, 3.697, 1.58313),  # 20
        (-13.788, d21, None),
        (48.031, 0.7, 1.8042),
        (12.596, d23, None),
        (58.376, 5.04, 1.76182),
        (-10.32, 0.01, 1.514),  # 25
        (-10.32, 0.899, 1.91082),
        (78.612, d27, None),  # 27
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
