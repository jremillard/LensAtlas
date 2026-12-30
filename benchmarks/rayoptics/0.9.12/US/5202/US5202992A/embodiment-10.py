"""Zoom lens, 13 elements, 7.16 to 41.17 mm, f/1.84 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d10, d14, d19, d23
    1: (0.7, 17.2, 4.84, 4.41, 2.05),
    2: (8.97, 8.93, 3.39, 5.86, 2.05774),
    3: (15.47, 2.43, 7.34, 1.91, 1.973269),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (9.4047, 0.00018717, 1.1352e-06, 0.0),
    21: (1.6627, 0.00020017, -2.4691e-06, -4.8691e-09),
}  # fmt: skip


def rows(d5, d10, d14, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (70.546, 0.8, 1.80518),  # 1
        (23.641, 3.9, 1.58913),
        (-62.331, 0.2, None),
        (18.073, 2.6, 1.62299),
        (48.524, d5, None),  # 5
        (21.283, 0.65, 1.713),
        (7.607, 2.5, None),
        (-10.275, 0.6, 1.6968),
        (9.928, 1.7, 1.84666),
        (132.466, d10, None),  # 10
        (9.797, 2.2, 1.6968),
        (11.442, 0.5, None),
        (13.259, 1.6, 1.492),
        (24.915, d14, None),
        (26.255, 1.8, 1.7725),  # 15
        (-57.961, 0.2, None),
        (24.983, 0.8, 1.84666),
        (7.796, 3.4, 1.713),
        (-65.123, d19, None),
        (-20.689, 1.8, 1.492),  # 20
        (-18.133, 1.7, None),
        (0.0, 4.9, 1.51633),
        (0.0, d23, None),  # 23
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
