"""Zoom lens, 9 elements, 28.5 to 170.11 mm, f/5.6 to 13.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13, d17
    1: (2.4, 2.8, 12.24, 8.201875),
    2: (4.32, 2.8, 3.62, 46.766272),
    3: (16.36, 0.2, 4.07, 52.551705),
    4: (17.45, 0.2, 1.99, 86.154427),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 7.7348e-05, 3.9897e-07, -3.6166e-09),
    11: (0.0, 0.00010069, 9.2198e-07, -1.1116e-08),
    14: (0.0, -1.1027e-05, 2.1498e-06, 2.938e-09),
    15: (0.0, -7.9575e-05, 1.7994e-06, 4.2939e-09),
}  # fmt: skip


def rows(d4, d8, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-26.203, 1.0, 1.84666),  # 1
        (-36.484, 0.1, None),
        (31.99, 3.0, 1.48749),
        (-49.626, d4, None),
        (-14.212, 1.0, 1.7725),  # 5
        (12.523, 0.21, None),
        (13.781, 2.16, 1.84666),
        (48.506, d8, None),
        (12.033, 1.0, 1.84666),
        (8.5, 3.28, 1.48749),  # 10
        (-35.964, 0.1, None),
        (24.204, 2.4, 1.48749),
        (-21.85, d13, None),
        (-104.12, 3.38, 1.58547),
        (-19.669, 2.88, None),  # 15
        (-9.498, 1.4, 1.72916),
        (347.877, d17, None),  # 17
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
