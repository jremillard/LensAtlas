"""Zoom lens, 11 elements, 3.41 to 134.48 mm, f/1.65 to 5.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.17  # no value depends on it

POSITIONS = {  # d7, d12, d15, d20, d26
    1: (0.52, 30.5, 9.06, 9.94, 1.176367),
    2: (23.56, 7.46, 3.3, 15.7, 1.178115),
    3: (29.32, 1.7, 17.61, 1.38, 1.171405),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.07355, -8.726e-05, 0.0, 0.0, 0.0),
    15: (722.6, -6.549e-05, 4.12e-07, 0.0, 0.0),
    16: (-1.294, -4.795e-05, 1.775e-07, 2.179e-09, -3.479e-11),
    17: (-34.32, 3.512e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d15, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (99.207, 1.7, 1.80518),  # 1
        (41.142, 5.45, 1.48749),
        (-325.945, 0.17, None),
        (43.541, 3.4, 1.48749),
        (298.33, 0.17, None),  # 5
        (26.891, 3.25, 1.60311),
        (65.488, d7, None),
        (50.09, 0.7, 2.0006),
        (5.971, 3.51, None),
        (-17.285, 0.6, 1.58313),  # 10
        (7.69, 2.8, 1.92286),
        (43.001, d12, None),
        (0.0, 1.3, None),
        (22.573, 2.7, 1.58313),
        (215.489, d15, None),  # 15
        (15.337, 2.7, 1.58313),
        (-53.052, 0.33, None),
        (123.556, 0.6, 1.84666),
        (11.628, 3.6, 1.51742),
        (-15.274, d20, None),  # 20
        (0.0, 0.3, 1.514),
        (0.0, 1.51, None),
        (0.0, 0.8, 1.544),
        (0.0, 0.6, None),
        (0.0, 0.75, 1.49),  # 25
        (0.0, d26, None),  # 26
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
