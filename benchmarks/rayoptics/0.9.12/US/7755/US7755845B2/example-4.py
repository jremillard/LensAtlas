"""Zoom lens, 12 elements, 3.56 to 135.9 mm, f/1.68 to 5.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.18  # no value depends on it

POSITIONS = {  # d7, d12, d17, d22, d28
    1: (0.51, 29.52, 8.43, 10.21, 1.159056),
    2: (22.86, 7.16, 2.62, 16.03, 1.151336),
    3: (28.44, 1.6, 17.48, 1.16, 1.076856),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.07355, -5.614e-05, 0.0, 0.0, 0.0),
    15: (722.6, -5.758e-05, 1.438e-07, 8.105e-09, -8.501e-11),
    18: (-0.7443, -0.000116, -1.361e-07, -3.897e-09, -3.075e-10),
    19: (52.77, 2.264e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d17, d22, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (101.61, 1.7, 1.80518),  # 1
        (41.262, 5.45, 1.48749),
        (-325.945, 0.17, None),
        (43.324, 3.4, 1.48749),
        (759.715, 0.17, None),  # 5
        (27.052, 3.25, 1.60311),
        (64.453, d7, None),
        (54.592, 0.7, 2.0006),
        (5.983, 3.51, None),
        (-18.302, 0.6, 1.58313),  # 10
        (7.635, 2.8, 1.92286),
        (40.197, d12, None),
        (0.0, 1.3, None),
        (37.58, 2.69, 1.58313),
        (215.489, 0.5, None),  # 15
        (22.721, 1.47, 1.48749),
        (47.528, d17, None),
        (14.96, 2.79, 1.58313),
        (-52.509, 0.33, None),
        (263.451, 0.6, 1.84666),  # 20
        (13.117, 3.6, 1.51742),
        (-16.817, d22, None),
        (0.0, 0.3, 1.514),
        (0.0, 1.51, None),
        (0.0, 0.8, 1.544),  # 25
        (0.0, 0.6, None),
        (0.0, 0.75, 1.49),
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
