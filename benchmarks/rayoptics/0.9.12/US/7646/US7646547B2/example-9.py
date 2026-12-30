"""Zoom lens, 6 elements, 7.51 to 21.62 mm, f/3.52 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.38  # no value depends on it

POSITIONS = {  # d3, d9, d11
    1: (16.73, 3.07, 3.0),
    2: (7.06, 4.92, 4.32),
    3: (2.66, 5.36, 8.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000162082, 2.91039e-05, -6.77478e-07, 2.77738e-09),
    2: (-7.78, 0.00014865, 3.03155e-05, -5.73951e-08, -2.86094e-08),
    3: (0.0, -0.000217097, 4.05765e-05, -1.09478e-06, 5.48292e-09),
    5: (-1.161, 0.00165505, 4.06561e-05, 1.08671e-06, 6.57786e-08),
    8: (13.238, 0.00449522, 0.000109698, 8.56693e-05, 6.16944e-06),
    10: (0.0, 0.000844619, 1.12866e-05, 3.76746e-07, 3.8877e-07),
}  # fmt: skip


def rows(d3, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-17.308, 0.7, 1.90366),  # 1
        (16.048, 1.0, 1.94595),
        (100.0, d3, None),
        (0.0, -0.4, None),
        (4.271, 2.05, 1.8061),  # 5
        (8.578, 0.7, 1.84666),
        (3.448, 2.02, 1.58313),
        (10.473, 0.64, None),
        (0.0, d9, None),
        (-20.803, 1.4, 1.497),  # 10
        (-36.578, d11, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.42, None),  # 15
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[10:-1])
print(json.dumps(out))
