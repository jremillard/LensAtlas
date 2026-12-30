"""Zoom lens, 26 elements, 5.72 to 45.77 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 0.29  # no value depends on it

POSITIONS = {  # d18, d25, d28, d48
    1: (1.77, 37.46, 3.76, 3.510387),
    2: (29.65, 6.4, 6.94, 3.50635),
    3: (37.14, 2.09, 3.76, 3.500678),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.56214e-07, 3.05113e-11, -3.74815e-14, 2.32871e-17),
    17: (0.0, -1.58587e-07, -6.6776e-11, -1.99034e-13, 3.07794e-17),
}  # fmt: skip


def rows(d18, d25, d28, d48):
    """Surfaces 1 to 48: radius (0 is flat), thickness, index."""
    return [
        (113.577, 2.4, 1.77621),  # 1
        (44.363, 18.83, None),
        (231.652, 2.0, 1.60548),
        (72.893, 14.97, None),
        (-138.775, 2.0, 1.62287),  # 5
        (201.067, 0.2, None),
        (86.927, 7.86, 1.76168),
        (262.711, 4.13, None),
        (-3701.675, 10.32, 1.48915),
        (-88.912, 10.59, None),  # 10
        (-13586.569, 11.14, 1.48915),
        (-58.018, 2.2, 1.76168),
        (-95.909, 0.2, None),
        (155.488, 2.2, 1.83932),
        (50.866, 14.19, 1.49845),  # 15
        (-123.918, 0.2, None),
        (45.871, 11.62, 1.62287),
        (-4289.933, d18, None),
        (34.542, 1.0, 1.88814),
        (16.839, 5.15, None),  # 20
        (-638.461, 0.8, 1.80811),
        (61.953, 5.83, None),
        (-16.556, 0.8, 1.77621),
        (57.905, 3.36, 1.93306),
        (-44.899, d25, None),  # 25
        (-26.199, 0.9, 1.77621),
        (29.282, 3.7, 1.81265),
        (-786.13, d28, None),
        (0.0, 2.3, None),
        (-369.12, 3.88, 1.53532),  # 30
        (-34.188, 0.15, None),
        (95.175, 10.11, 1.57392),
        (-22.019, 1.5, 1.88814),
        (-57.565, 14.0, None),
        (63.627, 6.2, 1.50349),  # 35
        (-241.89, 0.15, None),
        (88.509, 6.9, 1.50349),
        (-68.214, 0.15, None),
        (-172.36, 1.75, 1.88814),
        (34.188, 9.4, 1.50229),  # 40
        (-52.472, 0.15, None),
        (-261.12, 1.6, 1.83932),
        (28.109, 8.7, 1.48915),
        (-64.422, 0.15, None),
        (31.768, 5.0, 1.51356),  # 45
        (0.0, 8.27, None),
        (0.0, 55.5, 1.51825),
        (0.0, d48, None),  # 48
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
