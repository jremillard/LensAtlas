"""Zoom lens, 21 elements, 22 to 220 mm, f/2.8 to 3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d19, d22, d24
    1: (1.49, 59.74, 0.93, 0.92),
    2: (24.06, 26.23, 8.14, 4.66),
    3: (38.17, 10.28, 11.48, 3.15),
    4: (54.75, 1.44, 5.97, 0.91),
    5: (57.93, 1.75, 0.84, 2.57),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    12: (0.0, 6.38519e-08, -7.88128e-12, -5.68076e-15, 4.12523e-18, 0.0, 0.0, 0.0),
    19: (-0.979176, -6.36288e-06, -3.06175e-09, -1.92956e-10, 4.12826e-12, -3.8329e-14, 1.64257e-16, -2.68157e-19),
    23: (1.29259, -3.83963e-06, 7.01924e-10, 8.61632e-12, -9.42896e-14, 4.99889e-16, -1.28949e-18, 1.27458e-21),
}  # fmt: skip


def rows(d12, d19, d22, d24):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (-174.44713, 3.5, 1.673),  # 1
        (153.97756, 13.52357, None),
        (-155.8114, 4.24581, 1.43387),
        (-133.05063, 0.2, None),
        (210.57057, 12.84729, 1.43387),  # 5
        (-135.26466, 9.47969, None),
        (169.16697, 8.10824, 1.43387),
        (-470.04348, -0.36686, None),
        (118.33069, 7.66664, 1.43387),
        (-2507.61134, 0.32183, None),  # 10
        (75.69552, 7.25716, 1.43875),
        (321.10645, d12, None),
        (218.47799, 1.3, 2.00069),
        (21.24159, 6.21064, None),
        (-39.62224, 1.1, 1.696797),  # 15
        (31.10792, 6.62281, 1.85478),
        (-29.9559, 1.76093, None),
        (-23.58238, 1.1, 1.729157),
        (-89.20868, d19, None),
        (-51.1145, 1.3, 1.882997),  # 20
        (205.06221, 2.86492, 1.95906),
        (-225.86529, d22, None),
        (75.72234, 6.68565, 1.729157),
        (-51.94086, d24, None),
        (0.0, 1.98376, None),  # 25
        (316.90994, 5.16281, 1.496999),
        (-47.41995, 1.4, 1.95375),
        (-99.34837, 36.99807, None),
        (79.54948, 5.76096, 1.48749),
        (-53.23798, 4.59526, None),  # 30
        (62.81674, 5.79614, 1.54072),
        (-40.14168, 1.2, 2.00069),
        (33.44447, 1.92705, None),
        (36.25507, 5.10213, 1.48749),
        (-185.85375, 17.74395, None),  # 35
        (-132004.53376, 1.2, 1.882997),
        (43.4732, 6.13029, 1.808095),
        (-91.25475, 40.0, None),  # 38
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
print(json.dumps(out))
