"""Zoom lens, 19 elements, 16 to 192 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.8  # no value depends on it

POSITIONS = {  # d8, d16, d19, d34
    1: (0.97, 67.49, 2.13, 33.82763),
    2: (43.69, 13.97, 12.93, 33.83641),
    3: (64.47, 3.99, 2.13, 33.83839),
}


def rows(d8, d16, d19, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (214.145, 12.0, 1.56873),  # 1
        (-331.621, 0.2, None),
        (163.002, 10.5, 1.56873),
        (-1259.87, 3.5, None),
        (-277.248, 3.5, 1.76182),  # 5
        (332.597, 0.2, None),
        (94.687, 13.0, 1.48749),
        (-1639.118, d8, None),
        (-138.707, 3.5, 1.7725),
        (-70.125, 1.5, 1.62374),  # 10
        (38.021, 3.0, None),
        (251.015, 1.0, 1.58913),
        (28.58, 6.5, None),
        (-74.981, 1.0, 1.51633),
        (23.871, 4.0, 1.78472),  # 15
        (69.895, d16, None),
        (-37.62, 1.1, 1.51823),
        (29.953, 2.8, 1.54072),
        (0.0, d19, None),
        (287.733, 3.2, 1.48749),  # 20
        (-49.058, 0.2, None),
        (84.811, 2.8, 1.48749),
        (-199.315, 2.069, None),
        (87.487, 5.0, 1.47069),
        (-1092.277, 0.4, None),  # 25
        (33.706, 9.0, 1.47069),
        (-49.508, 2.0, 1.8061),
        (124.395, 18.0, None),
        (87.234, 2.0, 1.80518),
        (33.28, 3.0, None),  # 30
        (150.972, 6.5, 1.47069),
        (-45.363, 0.3, None),
        (31.936, 6.5, 1.47069),
        (-619.487, d34, None),  # 34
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
