"""Zoom lens, 9 elements, 4.76 to 45.9 mm, f/3.29 to 5.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.24  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.363, 16.345, 4.303, 3.387),
    2: (7.382, 2.712, 3.298, 9.613),
    3: (10.541, 0.635, 21.78, 2.505),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.25762e-06, -4.18657e-07, 4.19749e-09, -3.21999e-11),
    4: (0.0, 4.71092e-05, -7.07099e-07, 9.7566e-09, -6.16666e-11),
    11: (1.0675, -0.00129439, -4.77166e-05, -1.69266e-06, -5.70579e-08),
    12: (0.0, 0.000274998, -1.41239e-07, -9.33054e-07, 2.24465e-07),
    17: (0.0, 8.37015e-05, -4.18807e-05, 3.47417e-06, -7.69845e-08),
    18: (0.0, 0.000170356, -7.16715e-05, 5.54312e-06, -1.25037e-07),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (27.375, 0.95, 1.92286),  # 1
        (20.154, 0.12, None),
        (13.033, 3.198, 1.59201),
        (-100.291, d4, None),
        (192.186, 0.5, 1.883),  # 5
        (5.64, 2.55, None),
        (-23.403, 0.5, 1.7725),
        (23.403, 0.219, None),
        (11.331, 1.276, 1.94595),
        (44.154, d10, None),  # 10
        (5.629, 1.61, 1.59201),
        (-22.732, 0.1, None),
        (6.613, 1.621, 1.59282),
        (-6.953, 0.4, 1.60342),
        (3.448, 0.863, None),  # 15
        (0.0, d16, None),
        (13.582, 1.571, 1.5147),
        (-66.936, d18, None),
        (0.0, 0.8, 1.5168),
        (0.0, 0.7, None),  # 20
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
