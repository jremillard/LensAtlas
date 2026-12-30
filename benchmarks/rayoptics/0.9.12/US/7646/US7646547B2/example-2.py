"""Zoom lens, 6 elements, 7.51 to 21.51 mm, f/3.84 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.38  # no value depends on it

POSITIONS = {  # d3, d9, d11
    1: (17.59, 2.97, 8.18),
    2: (7.75, 5.98, 12.89),
    3: (2.43, 5.27, 20.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.74415e-05, 1.92625e-05, -6.74734e-07, 7.65589e-09),
    3: (0.0, 2.19531e-06, 2.08307e-05, -8.42305e-07, 1.11273e-08),
    5: (-1.653, 0.00164937, 1.7773e-05, -5.69688e-07, 4.77908e-08),
    8: (0.709, 0.00224931, 0.000147533, -2.26007e-06, 8.19389e-07),
    10: (0.0, 9.99841e-05, 1.25435e-05, -1.26758e-06, 4.12786e-08),
}  # fmt: skip


def rows(d3, d9, d11):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-14.278, 0.7, 1.90366),  # 1
        (11.423, 2.19, 1.94595),
        (101.992, d3, None),
        (0.0, -0.4, None),
        (4.853, 2.0, 1.8061),  # 5
        (6.262, 0.7, 1.84666),
        (3.448, 2.0, 1.58313),
        (7.042, 0.74, None),
        (0.0, d9, None),
        (14.0, 1.4, 1.497),  # 10
        (-20.483, d11, None),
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
