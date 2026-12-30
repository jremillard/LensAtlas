"""Zoom lens, 23 elements, 8.75 to 127 mm, f/1.72 to 2.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.44  # no value depends on it

POSITIONS = {  # d9, d18, d21
    1: (0.7161, 46.5657, 5.1631),
    2: (34.1772, 8.2694, 9.9982),
    3: (45.2766, 2.884, 4.2842),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -2.6356e-07, 1.8109e-11, -1.7028e-14),
    15: (0.0, -2.6178e-05, 5.3831e-08, -9.2878e-10),
}  # fmt: skip


def rows(d9, d18, d21):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (-322.513, 1.9, 1.80518),  # 1
        (176.425, 2.13, None),
        (205.888, 0.03, 1.49521),
        (205.888, 9.7, 1.43875),
        (-126.136, 6.74, None),  # 5
        (91.305, 8.25, 1.59319),
        (-660.378, 0.1, None),
        (53.727, 8.1, 1.59319),
        (191.954, d9, None),
        (73.337, 0.8, 1.90265),  # 10
        (12.235, 5.5, None),
        (-37.648, 1.8, 1.86074),
        (-22.32, 0.8, 1.7481),
        (35.012, 0.3, 1.49521),
        (35.012, 0.1, None),  # 15
        (24.512, 6.8, 1.6175),
        (-12.853, 0.8, 1.80411),
        (-53.955, d18, None),
        (-24.527, 0.9, 1.77279),
        (55.283, 2.65, 1.86074),  # 20
        (-214.676, d21, None),
        (-67.745, 3.45, 1.4645),
        (-27.963, 0.1, None),
        (51.651, 5.2, 1.4645),
        (-81.356, 0.1, None),  # 25
        (64.792, 7.1, 1.4645),
        (-38.604, 1.2, 1.86994),
        (-126.586, 36.26, None),
        (40.874, 6.0, 1.4645),
        (-56.383, 0.7, None),  # 30
        (-71.332, 1.0, 1.86994),
        (31.81, 7.6, 1.4645),
        (-43.593, 0.1, None),
        (124.299, 5.4, 1.50137),
        (-28.945, 1.0, 1.84042),  # 35
        (-119.274, 0.1, None),
        (28.648, 4.4, 1.4645),
        (457.701, 10.0, None),
        (0.0, 30.0, 1.60342),
        (0.0, 16.2, 1.5168),  # 40
        (0.0, 1.52, None),  # 41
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
