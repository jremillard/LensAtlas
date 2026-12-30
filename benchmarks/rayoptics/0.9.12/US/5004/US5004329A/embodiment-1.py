"""Zoom lens, 11 elements, 36.2 to 101.3 mm, f/4.65 to 6.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d20
    1: (1.6, 11.166, 6.993085),
    2: (9.526, 5.226, 21.645926),
    3: (13.236, 1.0, 47.568584),
}

ASPHERES = {  # surface: K, A4, A6
    15: (-2.1019, -1.3146e-05, 8.8522e-09),
    16: (-8.8201, -9.1236e-06, 3.3805e-07),
}  # fmt: skip


def rows(d5, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (24.7412, 1.0, 1.834),  # 1
        (13.0041, 3.2, 1.6516),
        (19.5652, 0.15, None),
        (14.972, 3.4, 1.60311),
        (51.5777, d5, None),  # 5
        (-18.7354, 0.8, 1.7725),
        (41.2491, 1.5268, None),
        (38.8962, 2.0, 1.84666),
        (-42.487, 1.0, None),
        (0.0, 1.0, None),  # 10
        (30.0121, 2.2, 1.60311),
        (-23.5046, 0.5958, None),
        (-18.2075, 0.8, 1.78472),
        (45.1166, 2.4, 1.60311),
        (-14.2181, d15, None),  # 15
        (-25.4568, 1.0, 1.7725),
        (91.1415, 3.2, 1.80518),
        (-34.4207, 3.8, None),
        (-12.468, 1.2, 1.7725),
        (-36.8324, d20, None),  # 20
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
