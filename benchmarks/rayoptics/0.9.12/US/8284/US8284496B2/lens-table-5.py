"""Zoom lens, 10 elements, 5.083 to 58.893 mm, f/3.245 to 6.300. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d3, d10, d16, d18
    1: (0.3, 13.255, 3.296, 4.16),
    2: (9.193, 6.212, 13.406, 4.16),
    3: (19.485, 2.378, 17.491, 4.16),
    4: (20.456, 1.598, 17.565, 4.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.35195e-06, -2.29098e-09, -7.4937e-12, 2.263e-13, -1.4664e-15),
    6: (0.0, -0.00137173, 3.18973e-05, -4.05423e-07, 1.1829e-08, -2.1783e-10),
    7: (0.0, -0.00283242, 3.8361e-05, -3.39659e-07, 0.0, 0.0),
    8: (0.0, -0.0013321, 3.8361e-05, -3.39659e-07, 0.0, 0.0),
    12: (0.0, -0.000424607, -1.37556e-05, 1.26882e-06, -1.3067e-07, 4.8714e-09),
    13: (0.0, 0.000480281, -1.0852e-05, 2.133e-06, -2.6027e-07, 1.0872e-08),
    17: (0.0, 0.000115108, -8.5746e-07, 0.0, 0.0, 0.0),
    18: (0.0, 6.41007e-05, -2.25212e-06, 1.1e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (19.9393, 0.9, 1.94595),  # 1
        (16.5045, 3.8, 1.59201),
        (-1023.5356, d3, None),
        (57.8193, 0.8, 1.883),
        (6.0512, 3.0813, None),  # 5
        (13937.0727, 0.7, 1.6935),
        (6.0041, 0.85, 1.63387),
        (12.3693, 0.3, None),
        (10.9029, 1.79, 1.92286),
        (19.3733, d10, None),  # 10
        (0.0, -0.1, None),
        (5.9431, 3.32, 1.59201),
        (-14.3881, 0.14, None),
        (6.3074, 1.88, 1.497),
        (-8.0245, 0.39, 1.61293),  # 15
        (3.6314, d16, None),
        (34988.2749, 2.72, 1.53071),
        (-10.5779, d18, None),
        (0.0, 0.3, 1.51633),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.41, None),  # 22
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[17:-1])
print(json.dumps(out))
