"""Zoom lens, 9 elements, 5.34 to 15.34 mm, f/2.79 to 4.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.27  # no value depends on it

POSITIONS = {  # d3, d9, d10, d16, d18
    1: (0.983, 7.26, 5.781, 2.14, 5.184361),
    2: (4.951, 3.292, 3.776, 3.006, 6.322101),
    3: (6.943, 1.3, 0.936, 3.335, 8.836328),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -0.00058146, -3.5256e-07, -1.11e-06, 9.7216e-09),
    11: (-0.2184, -0.00060173, -3.9633e-06, 5.171e-07, -1.9276e-08),
    17: (0.0, -9.0648e-05, 1.6145e-05, -1.1806e-06, 1.0627e-07),
}  # fmt: skip


def rows(d3, d9, d10, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (19.0276, 1.2, 1.84666),  # 1
        (13.5393, 3.589, 1.60311),
        (-422.2925, d3, None),
        (-644.156, 0.84, 1.7725),
        (4.6769, 1.796, None),  # 5
        (12.4221, 1.76, 1.80518),
        (0.0, 0.3, None),
        (-19.3978, 0.8, 1.51633),
        (112.3274, d9, None),
        (0.0, d10, None),  # 10
        (7.4109, 2.727, 1.58913),
        (-19.0346, 0.15, None),
        (8.1629, 2.046, 1.72916),
        (103.6201, 0.15, None),
        (14.0489, 0.7, 1.84666),  # 15
        (3.9993, d16, None),
        (10.7947, 1.676, 1.58913),
        (244.0022, d18, None),  # 18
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
