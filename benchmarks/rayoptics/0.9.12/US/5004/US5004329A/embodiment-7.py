"""Zoom lens, 12 elements, 36.2 to 101.3 mm, f/4.65 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d22
    1: (1.8, 11.129, 6.992553),
    2: (9.382, 5.135, 21.501534),
    3: (13.738, 0.8, 46.149949),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-2.0048, -1.6226e-05, 2.8923e-07, -6.0952e-09),
    20: (3.6353, -2.303e-05, -4.6389e-08, 5.7014e-10),
}  # fmt: skip


def rows(d5, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (24.0242, 1.0, 1.834),  # 1
        (12.9247, 3.2, 1.6516),
        (19.8891, 0.15, None),
        (14.8525, 3.4, 1.60311),
        (43.8371, d5, None),  # 5
        (-18.4385, 0.8, 1.7725),
        (40.2655, 1.4968, None),
        (37.0092, 2.0, 1.84666),
        (-40.0129, 1.0, None),
        (0.0, 1.0, None),  # 10
        (32.0959, 2.4, 1.60311),
        (-23.4848, 0.5997, None),
        (-18.3541, 0.8, 1.78472),
        (39.2988, 2.4, 1.60311),
        (-14.2198, d15, None),  # 15
        (-31.6191, 1.0, 1.7725),
        (90.723, 2.6, 1.80518),
        (-49.6815, 0.2, None),
        (-49.6815, 2.8, 1.68893),
        (-28.3231, 2.0, None),  # 20
        (-14.7992, 1.2, 1.7725),
        (-355.8696, d22, None),  # 22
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
