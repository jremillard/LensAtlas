"""Zoom lens, 12 elements, 29 to 102 mm, f/4.6 to 5.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d20, d24
    1: (25.5198, 22.9835, 15.6935, 38.500434),
    2: (5.0, 11.4616, 10.0268, 64.197379),
    3: (1.5, 1.5, 7.0365, 106.908032),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    22: (0.0, 1.4317e-05, 6.3138e-08, -5.8018e-10, 3.6692e-12, -8.2702e-15),
}  # fmt: skip


def rows(d6, d10, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (443.6869, 2.0, 1.7725),  # 1
        (32.5903, 3.441, None),
        (62.2498, 1.8, 1.7725),
        (36.5648, 0.15, None),
        (28.6069, 4.5, 1.84666),  # 5
        (42.3759, d6, None),
        (263.655, 1.9, 1.60311),
        (33.463, 1.495, None),
        (34.3196, 3.0, 1.5927),
        (125.3712, d10, None),  # 10
        (336.054, 2.8, 1.60311),
        (-97.4767, 0.15, None),
        (25.2075, 4.7, 1.6968),
        (-242.233, 1.0, None),
        (0.0, 1.0, None),  # 15
        (39.905, 4.7, 1.60311),
        (-74.7879, 1.5, 1.80518),
        (37.2953, 2.7, None),
        (-34.7291, 1.4, 1.801),
        (108.1482, d20, None),  # 20
        (52.7817, 6.0, 1.5927),
        (-40.4082, 0.15, None),
        (-77.9807, 1.6, 1.8061),
        (-198.0398, d24, None),  # 24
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
