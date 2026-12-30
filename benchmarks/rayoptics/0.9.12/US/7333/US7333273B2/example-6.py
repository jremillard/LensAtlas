"""Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d16, d22
    1: (34.961, 0.974, 12.362, 38.5),
    2: (9.516, 6.197, 7.139, 50.725),
    3: (1.1, 11.116, 2.219, 63.209),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 1.00191e-05, 1.95672e-08, -4.00558e-11, 1.18346e-13),
    18: (0.0, 3.95862e-05, 1.65623e-07, -1.92869e-10, 1.72254e-13),
}  # fmt: skip


def rows(d7, d12, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (64.1663, 1.0, 1.58913),  # 1
        (19.8759, 0.1, 1.55389),
        (17.6687, 8.7577, None),
        (-74.6681, 1.0, 1.51633),
        (29.9024, 4.3884, None),  # 5
        (41.8165, 2.574, 1.80518),
        (123.6822, d7, None),
        (45.8168, 2.7826, 1.48749),
        (-38.5977, 4.1127, None),
        (24.3027, 3.5, 1.51633),  # 10
        (-38.5376, 1.0, 1.84666),
        (-537.5618, d12, None),
        (0.0, 1.9099, None),
        (-38.1662, 2.0, 1.84666),
        (-19.0782, 1.0, 1.7725),  # 15
        (60.131, d16, None),
        (-40.0, 1.2188, 1.58518),
        (-27.7873, 0.1, None),
        (99.0502, 4.114, 1.58913),
        (-17.9625, 0.1, None),  # 20
        (-42.4892, 1.0, 1.84666),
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
