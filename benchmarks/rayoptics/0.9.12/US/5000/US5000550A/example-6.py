"""Zoom lens, 13 elements, 68 to 36 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d19, d25
    1: (0.53, 19.62, 2.25, 65.380908),
    2: (14.35, 11.23, 10.64, 59.146316),
    3: (41.57, 2.84, 19.03, 52.902519),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.08e-06, -3.95e-10, 8.48e-13, -7.06e-16),
}  # fmt: skip


def rows(d8, d15, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (170.401, 2.2, 1.7725),  # 1
        (38.654, 6.72, None),
        (27914.496, 2.61, 1.59551),
        (-199.923, 9.49, None),
        (-227.614, 1.88, 1.883),  # 5
        (74.754, 2.0, None),
        (76.89, 3.43, 1.84666),
        (1029.569, d8, None),
        (137.971, 1.5, 1.84666),
        (45.733, 5.23, 1.71299),  # 10
        (-215.202, 0.15, None),
        (57.161, 3.51, 1.816),
        (260.207, 0.15, None),
        (54.11, 3.56, 1.6968),
        (130.159, d15, None),  # 15
        (-390.802, 2.78, 1.84666),
        (-79.177, 2.0, 1.6968),
        (66.96, 2.94, None),
        (0.0, d19, None),
        (-180.697, 1.3, 1.84666),  # 20
        (42.99, 2.18, None),
        (-183.268, 1.96, 1.7725),
        (-70.432, 0.15, None),
        (62.463, 4.44, 1.7725),
        (-65.548, d25, None),  # 25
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
