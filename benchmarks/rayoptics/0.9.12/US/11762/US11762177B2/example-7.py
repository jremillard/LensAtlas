"""Zoom lens, 18 elements, 4.19 to 207.26 mm, f/1.65 to 5.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.21  # no value depends on it

POSITIONS = {  # d7, d15, d16, d27, d30, d33
    1: (0.92, 43.09, 27.01, 2.61, 2.09, 4.69597),
    2: (33.56, 10.45, 18.2, 6.61, 6.89, 4.702526),
    3: (40.72, 3.29, 4.09, 2.67, 24.95, 4.732729),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (-1.58516, 0.000164094, 3.2017e-07, 6.36155e-09),
    20: (0.0, 0.000137584, 5.19101e-07, 0.0),
}  # fmt: skip


def rows(d7, d15, d16, d27, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (216.197, 1.6, 1.83481),  # 1
        (40.786, 10.69, 1.497),
        (-234.581, 0.15, None),
        (45.549, 6.8, 1.497),
        (-370.602, 0.1, None),  # 5
        (47.545, 3.71, 1.497),
        (153.523, d7, None),
        (163.141, 0.8, 1.83481),
        (9.239, 4.22, None),
        (-755.048, 0.6, 1.804),  # 10
        (41.282, 1.65, None),
        (-34.651, 0.6, 1.7725),
        (60.533, 0.04, None),
        (21.661, 2.87, 1.95906),
        (176.665, d15, None),  # 15
        (0.0, d16, None),
        (13.632, 4.77, 1.43875),
        (58.133, 4.28, None),
        (10.283, 5.24, 1.43875),
        (92.592, 1.1, None),  # 20
        (-58.282, 0.7, 1.64),
        (10.947, 0.94, None),
        (22.419, 0.6, 1.64),
        (10.566, 4.2, 1.43875),
        (-26.885, 2.28, None),  # 25
        (10.292, 3.07, 1.43875),
        (79.393, d27, None),
        (140.722, 1.11, 1.95906),
        (-277.882, 0.4, 1.90525),
        (9.986, d30, None),  # 30
        (10.491, 0.6, 1.84666),
        (7.934, 4.78, 1.6968),
        (-52.312, d33, None),  # 33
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
