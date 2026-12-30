"""Zoom lens, 13 elements, 3.7 to 211 mm, f/3.5 to 7.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d22, d26
    1: (0.75, 31.5, 14.96, 2.62, 1.95, 9.08),
    2: (1.76, 12.39, 10.36, 3.17, 7.55, 13.16),
    3: (69.76, 1.0, 0.5, 8.9, 25.08, 8.95),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-0.663523, -7.0849e-05, -4.03698e-06, 1.25027e-08),
    16: (0.0, -6.30315e-05, -4.65521e-06, 5.44848e-08),
    19: (0.0, -0.000159928, 8.2088e-07, -1.06954e-07),
    20: (0.0, -0.000107073, 2.49004e-06, -2.2522e-07),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (78.206, 1.45, 1.91082),  # 1
        (50.467, 6.25, 1.43875),
        (-399.632, 0.05, None),
        (47.286, 3.8, 1.497),
        (181.357, d5, None),  # 5
        (146.744, 0.75, 1.883),
        (8.429, 4.14, None),
        (81.073, 0.6, 2.001),
        (22.495, 1.65, None),
        (-53.291, 0.6, 1.883),  # 10
        (53.291, 0.1, None),
        (19.117, 2.25, 1.95906),
        (1012.136, d13, None),
        (0.0, d14, None),
        (9.48, 2.9, 1.5316),  # 15
        (-51.494, 2.18, None),
        (33.436, 0.4, 1.6354),
        (8.679, 0.97, None),
        (21.478, 2.2, 1.5316),
        (-20.493, d20, None),  # 20
        (-40.801, 0.7, 1.5353),
        (27.732, d22, None),
        (24.471, 2.85, 1.5316),
        (-17.675, 0.7, None),
        (-17.443, 0.5, 1.6354),  # 25
        (-36.514, d26, None),
        (0.0, 0.8, 1.51633),
        (0.0, 0.5, None),  # 28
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
