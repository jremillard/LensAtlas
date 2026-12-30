"""Zoom lens, 12 elements, 6.18 to 46.559 mm, f/1.85 to 2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d22
    1: (0.9, 17.514, 4.894, 3.77, 1.16952),
    2: (10.366, 8.048, 3.1, 5.564, 1.169966),
    3: (17.114, 1.3, 7.164, 1.5, 1.169582),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.1636, -0.00025362, -7.995e-06, -1.7761e-08, -5.2061e-09),
    13: (-42.743, 2.4136e-06, -1.0381e-05, 1.1206e-07, -2.884e-09),
    16: (-0.2332, -0.0001471, 5.8796e-06, -1.1041e-06, 3.6142e-08),
}  # fmt: skip


def rows(d5, d10, d15, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (29.932, 0.9, 1.84666),  # 1
        (19.6563, 5.3, 1.56873),
        (635.8758, 0.15, None),
        (24.3164, 3.1, 1.60311),
        (104.0707, d5, None),  # 5
        (103.3221, 0.7, 1.7725),
        (7.2598, 3.3, None),
        (-10.2495, 0.7, 1.48749),
        (10.7539, 2.05, 1.84666),
        (61.4257, d10, None),  # 10
        (0.0, 1.4, None),
        (6.5887, 4.095, 1.6779),
        (-40.0436, 0.15, None),
        (18.0443, 0.7, 1.84666),
        (5.7498, d15, None),  # 15
        (9.7581, 2.45, 1.58913),
        (-42.3847, d17, None),
        (0.0, 1.6, 1.51633),
        (0.0, 4.4, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.6, 1.48749),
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
