"""Zoom lens, 15 elements, 3.45 to 12.27 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.17  # no value depends on it

POSITIONS = {  # d5, d15, d16, d23, d25, d28
    1: (0.75, 27.97, 17.97, 2.77, 5.89, 6.72),
    2: (7.67, 7.88, 6.01, 6.24, 13.48, 16.19),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 0.000202182, 2.53327e-06, -2.62556e-10),
    9: (0.0, 0.00024163, 1.89978e-06, 5.12985e-08),
    17: (-0.87483, -1.17633e-05, 1.36705e-06, -2.63087e-09),
    18: (0.0, 2.51294e-05, 1.75696e-06, -1.2507e-08),
}  # fmt: skip


def rows(d5, d15, d16, d23, d25, d28):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (101.121, 1.45, 1.83481),  # 1
        (54.11, 6.95, 1.43875),
        (-196.564, 0.05, None),
        (46.649, 4.9, 1.43875),
        (180.155, d5, None),  # 5
        (-605.164, 0.75, 1.883),
        (10.219, 1.78, None),
        (63.545, 0.6, 1.85135),
        (17.813, 1.76, None),
        (32.23, 0.6, 1.7725),  # 10
        (16.287, 1.79, None),
        (-69.142, 0.3, 2.001),
        (43.567, 0.1, None),
        (18.759, 2.1, 1.95906),
        (-194.297, d15, None),  # 15
        (0.0, d16, None),
        (10.237, 3.85, 1.55332),
        (-44.683, 0.23, None),
        (26.181, 0.6, 1.804),
        (11.064, 0.33, None),  # 20
        (12.699, 0.6, 2.001),
        (8.945, 4.2, 1.497),
        (-40.315, d23, None),
        (32.816, 0.7, 1.48749),
        (12.338, d25, None),  # 25
        (20.674, 2.5, 1.883),
        (-23.568, 0.5, 2.00069),
        (145.228, d28, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.0, None),  # 30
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
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 28, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[27:-1])
print(json.dumps(out))
