"""Zoom lens, 11 elements, 4.63 to 78.97 mm, f/3.92 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d11, d17, d20
    1: (0.47, 16.24, 7.71, 2.01),
    2: (13.16, 4.22, 7.69, 9.89),
    3: (22.04, 0.5, 20.86, 2.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-4987.96, -3.44592e-05, 8.9722e-06, -1.74458e-07, 8.04728e-10),
    7: (0.333333, -0.000250036, 3.67516e-05, -1.8499e-06, 8.76148e-08),
    13: (1.20904, -0.00142435, -2.45519e-05, -6.59501e-06, -9.74137e-07),
    14: (24.8242, -0.000209231, 3.82963e-05, -1.48471e-05, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (38.571, 0.82, 2.001),  # 1
        (21.791, 3.5, 1.497),
        (409.083, 0.05, None),
        (22.576, 2.9, 1.713),
        (153.948, d5, None),  # 5
        (269.023, 0.4, 1.85135),
        (6.049, 2.8, None),
        (-16.326, 0.3, 1.83481),
        (16.326, 0.17, None),
        (11.471, 1.4, 1.95906),  # 10
        (126.251, d11, None),
        (0.0, -0.2, None),
        (7.247, 1.6, 1.8061),
        (-18.505, 0.05, None),
        (5.027, 1.4, 1.59282),  # 15
        (32.322, 0.3, 2.00069),
        (3.749, d17, None),
        (11.933, 2.35, 1.63854),
        (-46.451, 0.4, 1.92286),
        (-125.623, d20, None),  # 20
        (0.0, 0.8, 1.51633),
        (0.0, 0.94, None),  # 22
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[19:-1])
print(json.dumps(out))
