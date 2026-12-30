"""Zoom lens, 12 elements, 4.41 to 82.24 mm, f/2.63 to 6.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d13, d15, d22, d24, d26, d28
    1: (0.7, 37.93, 14.23, 2.36, 3.95, 8.46, 0.991808),
    2: (27.91, 15.77, 4.71, 2.08, 9.58, 14.94, 0.992795),
    3: (110.83, 1.4, 1.41, 18.57, 27.53, 6.73, 0.983219),
    4: (4.81, 31.21, 10.64, 1.64, 6.71, 9.22, 0.992676),
    5: (63.99, 5.74, 3.98, 5.9, 8.8, 22.52, 0.999492),
    6: (94.03, 2.03, 3.15, 12.7, 12.08, 21.97, 1.011513),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-1.63057, 7.79666e-05, 1.05864e-08, -1.53239e-09),
    17: (25.2046, 4.21229e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d15, d22, d24, d26, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (307.978, 1.7, 1.8061),  # 1
        (85.602, 3.8, 1.497),
        (-610.374, 0.2, None),
        (75.989, 3.0, 1.7725),
        (228.098, d5, None),  # 5
        (28.794, 1.0, 1.883),
        (9.652, 2.8, None),
        (20.368, 0.8, 1.883),
        (13.623, 3.5, None),
        (-34.305, 0.7, 1.883),  # 10
        (56.477, 0.2, None),
        (22.818, 2.2, 1.94595),
        (394.804, d13, None),
        (0.0, 0.0, None),
        (0.0, d15, None),  # 15
        (10.237, 3.0, 1.58313),
        (-79.569, 1.82, None),
        (31.41, 0.7, 1.84666),
        (11.348, 0.9, None),
        (35.371, 2.0, 1.48749),  # 20
        (-19.032, 0.3, None),
        (0.0, d22, None),
        (18.619, 1.0, 1.48749),
        (10.303, d24, None),
        (14.182, 2.0, 1.48749),  # 25
        (32.84, d26, None),
        (0.0, 1.0, 1.51633),
        (0.0, d28, None),  # 28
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_4"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_5"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf_6"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[25:-1])
print(json.dumps(out))
