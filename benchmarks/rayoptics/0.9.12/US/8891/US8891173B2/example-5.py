"""Zoom lens, 14 elements, 3.12 to 31.26 mm, f/1.85 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.16  # no value depends on it

POSITIONS = {  # d5, d13, d14, d20, d22, d27, d31
    1: (0.76, 32.2, 9.79, 1.89, 3.13, 2.5, 0.428135),
    2: (5.33, 16.67, 16.1, 2.32, 7.35, 2.49, 0.436237),
    3: (29.25, 1.71, 1.21, 13.0, 2.28, 2.82, 0.429707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (-4.11855, -3.47729e-05, -1.83132e-07, -1.19784e-09, -1.23502e-10, -7.9177e-13),
    15: (-2.78522, 0.00015213, -5.03131e-07, 2.02356e-08, 1.38174e-10, -8.87037e-12),
    16: (3.35227, 0.000122604, 1.20989e-07, 1.1108e-08, -7.63185e-11, -2.55794e-12),
    21: (-85.4682, -3.90697e-05, 1.32877e-06, -2.37517e-07, -2.37318e-09, 5.18905e-10),
    22: (-0.995498, 0.000403442, -6.53274e-06, -1.90482e-07, 7.91243e-09, 3.70686e-10),
}  # fmt: skip


def rows(d5, d13, d14, d20, d22, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (80.016, 1.5, 1.84666),  # 1
        (34.961, 6.24, 1.60311),
        (507.3, 0.2, None),
        (37.589, 2.74, 1.7859),
        (122.368, d5, None),  # 5
        (-1239.3, 0.9, 1.804),
        (8.462, 2.82, None),
        (55.043, 0.8, 1.7433),
        (27.169, 1.07, None),
        (-34.09, 0.8, 1.7859),  # 10
        (19.129, 0.3, None),
        (17.181, 2.0, 1.92286),
        (250.279, d13, None),
        (0.0, d14, None),
        (13.137, 3.5, 1.58313),  # 15
        (-54.509, 4.99, None),
        (16.547, 0.5, 1.92286),
        (9.181, 1.78, None),
        (12.632, 2.46, 1.6968),
        (-24.098, d20, None),  # 20
        (-33.872, 0.5, 1.55332),
        (8.608, d22, None),
        (18.028, 1.32, 1.59282),
        (140.663, 0.3, None),
        (15.817, 0.5, 1.92286),  # 25
        (10.106, 2.92, 1.713),
        (-44.976, d27, None),
        (0.0, 1.86, 1.51633),
        (0.0, 1.15, None),
        (0.0, 0.5, 1.49),  # 30
        (0.0, d31, None),  # 31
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
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[26:-1])
print(json.dumps(out))
