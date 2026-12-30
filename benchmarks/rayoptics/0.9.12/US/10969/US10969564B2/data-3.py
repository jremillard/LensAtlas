"""Zoom lens, 13 elements, 9.06 to 42.7 mm, f/1.85 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.45  # no value depends on it

POSITIONS = {  # d3, d11, d12, d18, d20, d22, d26
    1: (0.38, 13.11, 4.88, 5.45, 4.39, 2.72, 2.88),
    2: (7.08, 3.52, 3.76, 3.48, 8.29, 2.49, 7.14),
    3: (17.14, 0.45, 0.55, 1.0, 14.61, 5.31, 6.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 6.73021e-05, -6.32712e-07, 5.37667e-09, -1.81487e-11, 0.0),
    5: (-5.09661, 0.000472341, -3.82321e-06, 4.93153e-08, -2.74191e-10, 2.82116e-12),
    13: (0.0, -2.35365e-05, 4.97735e-07, -1.19326e-08, 2.23624e-10, -1.70892e-12),
    14: (0.0, 3.1817e-05, 1.82901e-07, -6.56881e-10, 0.0, 0.0),
    21: (0.0, -7.47329e-06, -5.74378e-09, -1.42226e-09, 1.62652e-11, 0.0),
    25: (0.0, -2.83957e-05, -4.7338e-07, 3.65458e-10, -2.01983e-11, 0.0),
    26: (0.0, 1.51821e-05, -7.27323e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d11, d12, d18, d20, d22, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (34.208, 0.94, 1.95906),  # 1
        (22.715, 3.8, 1.883),
        (192.857, d3, None),
        (245.905, 0.8, 1.85135),
        (11.533, 3.4, None),  # 5
        (-68.365, 1.0, 1.92286),
        (-31.499, 0.94, None),
        (-15.186, 0.49, 1.804),
        (39.856, 0.1, None),
        (29.223, 1.33, 1.94595),  # 10
        (-1104.115, d11, None),
        (0.0, d12, None),
        (16.899, 2.67, 1.76802),
        (-54.781, 0.1, None),
        (10.406, 2.28, 1.60311),  # 15
        (32.635, 0.45, 1.85478),
        (9.102, 3.18, None),
        (0.0, d18, None),
        (21.136, 2.95, 1.497),
        (-43.045, d20, None),  # 20
        (34.989, 1.58, 1.76802),
        (286.445, d22, None),
        (-23.907, 0.53, 1.76182),
        (44.669, 0.05, None),
        (18.603, 2.15, 1.85135),  # 25
        (77.395, d26, None),
        (0.0, 1.2, 1.51633),
        (0.0, 1.0, None),  # 28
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
print(json.dumps(out))
