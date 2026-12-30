"""Zoom lens, 16 elements, 28.976 to 290.487 mm, f/4.82 to 7.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d31
    1: (0.901, 22.641, 20.363, 37.717287),
    2: (22.162, 9.62, 7.568, 77.372217),
    3: (39.201, 1.3, 0.9, 134.87257),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    30: (0.0, -1.2826e-05, -4.6618e-09, -3.3351e-11, 1.1244e-13),
}  # fmt: skip


def rows(d5, d14, d21, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (107.58, 2.8, 1.84666),  # 1
        (62.629, 8.3, 1.48749),
        (-267.255, 0.1, None),
        (46.82, 6.0, 1.48749),
        (168.753, d5, None),  # 5
        (230.923, 1.6, 1.7725),
        (17.931, 5.1, None),
        (-49.633, 1.3, 1.7725),
        (45.863, 0.1, None),
        (32.904, 4.65, 1.80518),  # 10
        (-23.973, 1.0, 1.788),
        (-83.06, 1.084, None),
        (-33.713, 1.2, 1.804),
        (-515.583, d14, None),
        (0.0, 0.65, None),  # 15
        (54.213, 4.0, 1.497),
        (-45.737, 0.12, None),
        (43.365, 3.8, 1.48749),
        (-123.017, 1.774, None),
        (-42.636, 1.25, 1.84666),  # 20
        (-211.183, d21, None),
        (41.353, 4.7, 1.497),
        (-161.067, 5.159, None),
        (323.865, 1.65, 1.7725),
        (67.167, 1.0, None),  # 25
        (79.385, 3.7, 1.51823),
        (-231.468, 0.15, None),
        (43.639, 4.4, 1.54814),
        (-112.898, 5.036, None),
        (-81.165, 1.5, 1.83481),  # 30
        (70.311, d31, None),  # 31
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
print(json.dumps(out))
