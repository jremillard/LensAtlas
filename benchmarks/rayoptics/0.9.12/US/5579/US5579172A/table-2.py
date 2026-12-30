"""Zoom lens, 22 elements, 8.27 to 159.5 mm, f/1.81 to 2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.41  # no value depends on it

POSITIONS = {  # d9, d17, d20
    1: (0.5718, 52.0518, 5.783),
    2: (35.7308, 10.3298, 12.346),
    3: (47.9889, 5.3941, 5.0236),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-3.9093, -1.6643e-07, 2.1587e-11, -2.7964e-14, 7.436e-18),
}  # fmt: skip


def rows(d9, d17, d20):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (-319.712, 1.9, 1.80518),  # 1
        (178.861, 2.35, None),
        (145.496, 0.11, 1.49521),
        (145.496, 12.5, 1.43875),
        (-168.884, 6.96, None),  # 5
        (100.108, 11.1, 1.59319),
        (-295.247, 0.09, None),
        (57.607, 8.3, 1.59319),
        (173.592, d9, None),
        (73.633, 0.81, 1.90265),  # 10
        (12.09, 5.7, None),
        (-53.922, 4.8, 1.86074),
        (-13.65, 1.0, 1.80411),
        (68.093, 0.1, None),
        (20.39, 5.0, 1.6175),  # 15
        (-30.0, 0.81, 1.86994),
        (65.662, d17, None),
        (-27.543, 0.81, 1.84042),
        (51.0, 3.2, 1.86074),
        (-138.389, d20, None),  # 20
        (-105.322, 4.7, 1.5168),
        (-30.168, 0.1, None),
        (54.182, 5.2, 1.5186),
        (-115.102, 0.1, None),
        (50.239, 6.7, 1.4645),  # 25
        (-54.0, 2.0, 1.86994),
        (561.007, 38.25, None),
        (41.485, 6.1, 1.4645),
        (-45.254, 0.7, None),
        (-55.06, 1.5, 1.86994),  # 30
        (27.738, 7.0, 1.5168),
        (-57.22, 0.1, None),
        (78.228, 6.1, 1.58144),
        (-27.233, 1.5, 1.86994),
        (-4389.24, 0.1, None),  # 35
        (35.109, 5.5, 1.4645),
        (-68.189, 10.0, None),
        (0.0, 30.0, 1.60342),
        (0.0, 16.2, 1.5168),
        (0.0, 1.27, None),  # 40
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
