"""Zoom lens, 11 elements, 4.79 to 94.51 mm, f/1.65 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d13, d18, d21
    1: (0.75, 27.16, 9.79, 6.84),
    2: (20.29, 7.62, 4.44, 12.2),
    3: (26.46, 1.45, 14.5, 2.13),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9
    15: (-0.906891, -1.0353e-05, 0.0, 3.25109e-06, 0.0, -2.6061e-08, 0.0, -9.36882e-10),
    16: (-19.3183, -7.69346e-06, 0.0, 6.25992e-06, 0.0, -1.26916e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (65.056, 1.6, 1.84666),  # 1
        (27.426, 6.97, 1.6968),
        (14215.813, 0.17, None),
        (26.685, 3.36, 1.804),
        (65.55, d5, None),  # 5
        (67.371, 0.6, 1.883),
        (6.752, 1.89, None),
        (17.676, 0.5, 1.7725),
        (10.227, 1.99, None),
        (-23.921, 0.5, 1.804),  # 10
        (47.138, 0.31, None),
        (15.385, 1.74, 1.94595),
        (155.525, d13, None),
        (0.0, 1.3, None),
        (10.789, 4.29, 1.58313),  # 15
        (-30.027, 0.5, None),
        (16.148, 0.8, 1.84666),
        (9.383, d18, None),
        (18.143, 3.31, 1.51633),
        (-8.905, 0.6, 1.84666),  # 20
        (-14.452, d21, None),
        (0.0, 2.25, 1.51633),
        (0.0, 3.38, None),  # 23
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[20:-1])
print(json.dumps(out))
