"""Zoom lens, 13 elements, 7.2 to 41.68 mm, f/1.84 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d10, d14, d19, d23
    1: (0.7, 17.2, 4.84, 4.41, 2.12),
    2: (8.97, 8.93, 3.39, 5.86, 1.894192),
    3: (15.47, 2.43, 7.34, 1.91, 2.059953),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (11.381, 0.00023706, 1.0552e-06, 0.0),
    21: (5.7621, 0.0001531, -2.372e-06, -4.8691e-09),
}  # fmt: skip


def rows(d5, d10, d14, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (81.285, 0.8, 1.80518),  # 1
        (23.074, 3.9, 1.58913),
        (-65.224, 0.2, None),
        (18.874, 2.6, 1.62299),
        (83.931, d5, None),  # 5
        (113.224, 0.65, 1.713),
        (7.922, 2.5, None),
        (-10.842, 0.6, 1.6968),
        (11.737, 1.7, 1.84666),
        (-61.554, d10, None),  # 10
        (9.543, 2.2, 1.6968),
        (18.99, 0.5, None),
        (105.609, 1.6, 1.492),
        (26.429, d14, None),
        (26.998, 1.8, 1.7725),  # 15
        (-32.348, 0.2, None),
        (20.766, 0.8, 1.84666),
        (7.019, 3.4, 1.713),
        (7196.298, d19, None),
        (-17.539, 1.8, 1.492),  # 20
        (-27.265, 1.69, None),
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
