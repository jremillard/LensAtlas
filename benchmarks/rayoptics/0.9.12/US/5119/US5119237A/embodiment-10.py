"""Zoom lens, 11 elements, 6.181 to 34.916 mm, f/2 to 3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.31  # no value depends on it

POSITIONS = {  # d3, d8, d9, d17, d25
    1: (1.1, 18.259, 8.307, 1.0, 2.227915),
    2: (12.039, 7.32, 5.967, 3.34, 2.227859),
    3: (18.359, 1.0, 1.509, 7.798, 2.227997),
}


def rows(d3, d8, d9, d17, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (27.4156, 1.2, 1.84666),  # 1
        (17.5554, 3.7, 1.72916),
        (299.8897, d3, None),
        (-328.5711, 0.8, 1.834),
        (8.7329, 1.98, None),  # 5
        (-11.3687, 0.7, 1.72342),
        (10.0021, 2.8, 1.84666),
        (-23.3617, d8, None),
        (0.0, d9, None),
        (23.3201, 2.7, 1.65844),  # 10
        (-20.0228, 0.15, None),
        (11.2746, 2.9, 1.58904),
        (-167.1643, 0.46, None),
        (-21.8933, 6.0, 1.80518),
        (10.7636, 0.22, None),  # 15
        (14.0734, 2.8, 1.58904),
        (-15.8124, d17, None),
        (83.1097, 1.0, 1.801),
        (5.7463, 0.34, None),
        (7.6305, 2.8, 1.5927),  # 20
        (-22.3407, 1.0, None),
        (0.0, 2.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 0.6, 1.51633),
        (0.0, d25, None),  # 25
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
