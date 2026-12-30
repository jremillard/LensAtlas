"""Zoom lens, 17 elements, 7.26 to 74.751 mm, f/2.8 to 3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.36  # no value depends on it

POSITIONS = {  # d6, d15, d18, d23, d26, d31
    1: (1.36006, 54.96399, 17.14336, 1.5, 7.83356, 5.02576),
    2: (12.49834, 24.89992, 12.8329, 3.5057, 7.5287, 7.63538),
    3: (30.21824, 12.03611, 9.24821, 6.35732, 6.60733, 9.28981),
    4: (47.74332, 4.74729, 6.81249, 8.9213, 5.9819, 9.78699),
    5: (58.25431, 1.70314, 1.02608, 16.08346, 6.80232, 7.59082),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -1.4437e-05, 2.9795e-09, -9.7997e-12),
    19: (0.0, -1.9829e-05, -1.249e-08, 9.5912e-12),
    28: (0.0, -8.0968e-06, -1.4115e-08, -3.7788e-10),
}  # fmt: skip


def rows(d6, d15, d18, d23, d26, d31):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (79.8928, 2.6, 1.84666),  # 1
        (56.5419, 0.0932, None),
        (56.8568, 7.2921, 1.497),
        (279.2946, 0.2, None),
        (71.474, 5.1087, 1.60311),  # 5
        (368.5676, d6, None),
        (297.1098, 1.5, 1.7725),
        (16.7226, 8.2214, None),
        (-58.5814, 1.3643, 1.7725),
        (42.9833, 2.8172, None),  # 10
        (44.954, 2.4853, 1.68893),
        (67.591, 0.5, 1.53508),
        (60.4446, 2.4132, None),
        (-152.6589, 2.7489, 1.84666),
        (-43.1824, d15, None),  # 15
        (1521.7545, 1.2383, 1.6968),
        (103.2631, 1.3581, None),
        (0.0, d18, None),
        (19.8319, 6.0797, 1.497),
        (-98.1431, 0.1774, None),  # 20
        (41.2385, 1.141, 1.8044),
        (13.612, 5.6638, 1.60311),
        (-105.3016, d23, None),
        (-60.3378, 0.9, 1.51633),
        (11.2684, 2.0556, 1.84666),  # 25
        (16.0592, d26, None),
        (57.5023, 3.0046, 1.497),
        (-29.3958, 0.15, None),
        (60.6802, 4.8459, 1.60311),
        (-12.9748, 1.0, 1.84666),  # 30
        (-47.6191, d31, None),
        (0.0, 16.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 2.6, 1.54771),
        (0.0, 1.0, None),  # 35
        (0.0, 0.75, 1.51633),
        (0.0, 1.24, None),  # 37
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
