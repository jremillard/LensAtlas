"""Zoom lens, 17 elements, 4.10 to 72.53 mm, f/1.66 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.2  # no value depends on it

POSITIONS = {  # d8, d16, d27, d32
    1: (0.77, 48.62, 12.77, 5.81),
    2: (10.84, 38.55, 11.95, 6.63),
    3: (16.78, 32.61, 11.37, 7.21),
    4: (35.08, 14.31, 9.27, 9.32),
    5: (41.94, 7.45, 9.34, 9.25),
    6: (46.52, 2.88, 11.82, 6.77),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    12: (-15.0514, 0.0, 6.00285e-05, 0.0, -1.50604e-07, 0.0, -1.01899e-09, 0.0, 2.69112e-11, 0.0, 4.79984e-14),
    23: (6.02208, 1.77478e-05, 0.0, -2.17672e-06, 0.0, -5.57323e-09, 0.0, 2.05066e-10, 0.0, -1.17497e-12, 0.0),
    24: (-4.79881, 5.67317e-06, 0.0, -3.80459e-06, 0.0, 2.38819e-08, 0.0, -8.23521e-11, 0.0, 0.0, 0.0),
    28: (0.00600573, 0.0, 1.94847e-05, 0.0, -2.31853e-07, 0.0, 1.72707e-09, 0.0, 2.04797e-11, 0.0, 0.0),
    29: (-7.31653, 0.0, 3.06179e-05, 0.0, -2.22436e-07, 0.0, 1.98088e-09, 0.0, 2.07228e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d27, d32):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (318.471, 3.2, 1.84666),  # 1
        (79.665, 1.88, None),
        (105.168, 7.87, 1.59319),
        (-443.202, 0.2, None),
        (60.442, 8.61, 1.497),  # 5
        (457.728, 0.2, None),
        (52.824, 4.55, 1.83481),
        (112.737, d8, None),
        (65.502, 1.15, 2.00069),
        (10.807, 3.9, None),  # 10
        (105.788, 1.0, 1.864),
        (31.349, 2.41, None),
        (-26.972, 0.85, 1.7725),
        (35.658, 1.19, None),
        (31.147, 3.1, 1.94595),  # 15
        (-55.157, d16, None),
        (0.0, 2.73, None),
        (94.677, 0.8, 1.883),
        (15.502, 4.2, 1.84666),
        (-25.424, 0.14, None),  # 20
        (-22.315, 0.8, 2.0033),
        (65.817, 4.75, None),
        (47.103, 3.6, 1.58313),
        (-26.35, 0.2, None),
        (-204.574, 2.0, 1.48749),  # 25
        (-34.181, 0.8, 1.80518),
        (-236.092, d27, None),
        (30.446, 3.6, 1.58313),
        (-47.912, 0.2, None),
        (89.803, 0.9, 1.92286),  # 30
        (29.082, 3.5, 1.51633),
        (-37.022, d32, None),
        (0.0, 0.8, 1.5242),
        (0.0, 2.43, 1.544),
        (0.0, 1.5, None),  # 35
        (0.0, 20.0, 1.58913),
        (0.0, 0.5, 1.49831),
        (0.0, 0.5, None),  # 38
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
print(json.dumps(out))
