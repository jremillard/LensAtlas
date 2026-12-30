"""Zoom lens for reflex cameras, 10 elements, 29.65 to 74.83 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d20, d21
    1: (37.09, 2.34, 18.45, 0.0, 44.13435),
    2: (11.08, 10.72, 10.07, 8.37, 44.12773),
    3: (0.91, 19.09, 1.7, 16.75, 44.12721),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 5.259191e-06, -8.361761e-09, 1.1271e-10, -3.658179e-13),
}  # fmt: skip


def rows(d6, d12, d16, d20, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (59.321, 1.8, 1.7725),  # 1
        (23.928, 6.9, None),
        (-281.686, 1.6, 1.7725),
        (46.196, 0.1, None),
        (33.427, 3.9, 1.80518),  # 5
        (83.983, d6, None),
        (58.116, 1.45, 1.84666),
        (26.317, 0.12, None),
        (27.522, 4.0, 1.6968),
        (-134.358, 0.1, None),  # 10
        (36.762, 3.15, 1.6968),
        (-228.351, d12, None),
        (0.0, 1.75, None),
        (-47.294, 2.1, 1.85026),
        (-23.767, 1.3, 1.60311),  # 15
        (50.584, d16, None),
        (168.851, 1.0, 1.71736),
        (29.281, 0.4, None),
        (32.347, 6.0, 1.60311),
        (-39.707, d20, None),  # 20
        (0.0, d21, None),  # 21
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
