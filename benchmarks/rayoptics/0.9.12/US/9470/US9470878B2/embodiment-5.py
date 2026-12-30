"""Zoom lens, 12 elements, 4.5 to 100 mm, f/3.4 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22
    1: (0.73, 14.72, 6.95, 2.13),
    2: (15.85, 3.86, 5.96, 10.6),
    3: (27.33, 0.47, 26.1, 2.85),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (3147.33, -3.99973e-05, -1.03888e-07, 1.75141e-07, -4.16277e-09),
    7: (0.72119, -0.00015758, 6.67071e-06, -4.34025e-07, 3.41279e-08),
    13: (-0.35696, -0.000276368, 5.94185e-06, -5.23976e-07, -3.97152e-08),
    14: (43.828, 4.41443e-05, 1.38683e-05, -1.28696e-06, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (54.206, 0.82, 1.85478),  # 1
        (29.47, 3.6, 1.497),
        (-645.372, 0.05, None),
        (27.731, 2.9, 1.713),
        (128.042, d5, None),  # 5
        (-391.885, 0.4, 1.85135),
        (6.672, 2.08, None),
        (-13.0, 0.3, 1.7725),
        (13.0, 0.17, None),
        (10.234, 1.4, 1.95906),  # 10
        (63.213, d11, None),
        (0.0, -0.2, None),
        (5.75, 1.6, 1.6935),
        (-44.565, 0.05, None),
        (6.656, 1.4, 1.60311),  # 15
        (158.946, 0.3, 2.001),
        (4.3, 0.5, None),
        (11.565, 1.0, 1.91082),
        (40.961, d19, None),
        (13.827, 2.8, 1.7725),  # 20
        (-32.346, 0.4, 1.92286),
        (-211.75, d22, None),
        (0.0, 0.8, 1.51633),
        (0.0, 0.9, None),  # 24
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[21:-1])
print(json.dumps(out))
