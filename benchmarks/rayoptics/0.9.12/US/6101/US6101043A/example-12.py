"""Zoom lens, 11 elements, 5.1 to 48.7 mm, f/2.81 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d15, d21, d23
    1: (0.5, 12.417, 5.685, 1.15, 2.366578),
    2: (13.356, 5.161, 1.809, 5.026, 2.366761),
    3: (23.059, 0.5, 0.2, 6.635, 2.393105),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.00033469, 3.9659e-06, -8.5661e-08, 0.0),
    7: (0.0, 0.00028413, 1.569e-05, 5.6334e-07, 0.0),
    12: (0.0, -0.00064367, -2.069e-05, 9.6767e-08, -1.7214e-07),
    13: (0.0, -0.00028758, -7.2834e-06, -1.1256e-06, -1.0975e-07),
    18: (0.0, -0.0047552, 0.00018708, -1.0431e-05, 2.4544e-07),
    19: (0.0, -0.0053185, 0.00021778, -1.3316e-05, 0.0),
}  # fmt: skip


def rows(d5, d10, d15, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (33.573, 0.8, 1.84666),  # 1
        (24.414, 2.746, 1.4931),
        (-381.263, 0.1, None),
        (22.675, 1.904, 1.48749),
        (55.836, d5, None),  # 5
        (75.409, 0.7, 1.7725),
        (7.577, 4.153, None),
        (-8.104, 0.6, 1.7725),
        (11.284, 1.17, 1.84666),
        (-27.352, d10, None),  # 10
        (0.0, 0.5, None),
        (5.838, 1.882, 1.60021),
        (-368.366, 0.1, None),
        (8.835, 0.5, 1.84666),
        (5.247, d15, None),  # 15
        (5.021, 2.899, 1.48749),
        (-19.996, 0.1, None),
        (7.465, 0.72, 1.8453),
        (3.677, 0.5, None),
        (4.985, 2.292, 1.48749),  # 20
        (6.356, d21, None),
        (0.0, 3.4, 1.5168),
        (0.0, d23, None),  # 23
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
