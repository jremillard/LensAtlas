"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d16, d22
    1: (34.105, 1.04, 12.211, 38.5),
    2: (9.173, 6.236, 7.009, 52.275),
    3: (1.1, 11.08, 2.173, 66.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.05417e-05, 1.23041e-08, -9.58113e-12, 3.55941e-14),
    18: (0.0, 3.75962e-05, 1.51983e-07, -4.00722e-10, 3.69316e-13),
}  # fmt: skip


def rows(d7, d12, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (65.329, 1.0, 1.58913),  # 1
        (19.6848, 0.1, 1.55389),
        (17.4453, 8.8628, None),
        (-74.525, 1.0, 1.51633),
        (29.1392, 4.056, None),  # 5
        (41.846, 2.7483, 1.80518),
        (140.031, d7, None),
        (42.0101, 2.7332, 1.48749),
        (-42.2685, 4.7621, None),
        (24.2832, 3.5, 1.51633),  # 10
        (-46.842, 1.0, 1.84666),
        (462.4247, d12, None),
        (0.0, 1.8772, None),
        (-40.19, 2.0, 1.84666),
        (-21.1336, 1.0, 1.7725),  # 15
        (70.4504, d16, None),
        (-40.0, 0.9463, 1.58518),
        (-35.1163, 0.1, None),
        (76.8171, 4.0986, 1.58913),
        (-18.7592, 0.1, None),  # 20
        (-54.0847, 1.0, 1.84666),
        (0.0, d22, None),  # 22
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
