"""Zoom lens, 10 elements, 5.086 to 58.890 mm, f/3.251 to 6.300. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.25  # no value depends on it

POSITIONS = {  # d3, d11, d17, d19
    1: (0.3, 15.63, 3.139, 4.542),
    2: (8.86, 7.39, 13.84, 3.894),
    3: (19.305, 2.493, 16.991, 4.542),
    4: (20.143, 1.796, 17.739, 3.879),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.34805e-06, -2.36501e-09, -7.4937e-12, 2.263e-13, -1.4664e-15),
    6: (0.0, -0.000121192, -2.12253e-05, 2.33239e-07, 1.1829e-08, -2.1783e-10),
    7: (0.0, -0.00179232, -2.61352e-05, 6.28232e-07, 0.0, 0.0),
    8: (0.0, -0.00216063, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -0.000497586, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, -0.000396232, -1.62403e-05, 1.26882e-06, -1.3067e-07, 4.8714e-09),
    14: (0.0, 0.000381327, -1.0852e-05, 2.133e-06, -2.6027e-07, 1.0872e-08),
    18: (0.0, 1.0064e-05, -8.5746e-07, 0.0, 0.0, 0.0),
    19: (0.0, -3.00176e-05, -2.64213e-06, 1.1e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d11, d17, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (19.8964, 0.9, 1.94595),  # 1
        (16.5301, 3.8, 1.59201),
        (-1470.7525, d3, None),
        (89.7363, 0.8, 1.883),
        (6.4923, 3.0472, None),  # 5
        (3533.2262, 0.7, 1.77377),
        (6.4369, 0.2, None),
        (6.5171, 0.85, 1.72151),
        (12.7331, 0.3, None),
        (9.7949, 1.79, 1.92286),  # 10
        (18.3686, d11, None),
        (0.0, -0.1, None),
        (5.9399, 3.32, 1.59201),
        (-16.8713, 0.14, None),
        (6.5405, 1.88, 1.497),  # 15
        (-8.479, 0.39, 1.61293),
        (3.6221, d17, None),
        (126339.7743, 2.72, 1.53071),
        (-10.9935, d19, None),
        (0.0, 0.3, 1.51633),  # 20
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.41, None),  # 23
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[18:-1])
print(json.dumps(out))
