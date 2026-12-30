"""Zoom lens, 25 elements, 7.64 to 146.7 mm, f/2.27 to 3.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30
EPD = 0.38  # no value depends on it

POSITIONS = {  # d18, d24, d26, d29, d50
    1: (2.24, 4.23, 56.13, 11.22, 9.837701),
    2: (43.13, 3.66, 12.35, 14.68, 9.848464),
    3: (61.99, 3.91, 5.81, 2.11, 9.860537),
}


def rows(d18, d24, d26, d29, d50):
    """Surfaces 1 to 50: radius (0 is flat), thickness, index."""
    return [
        (-850.595, 2.1, 1.7725),  # 1
        (80.028, 17.18, None),
        (-243.159, 1.9, 1.7725),
        (8548.804, 1.0, None),
        (107.753, 5.46, 1.84665),  # 5
        (232.963, 1.0, None),
        (204.538, 7.43, 1.43387),
        (-383.888, 15.0, None),
        (228.09, 2.0, 1.84665),
        (83.953, 1.2, None),  # 10
        (90.418, 12.51, 1.43387),
        (-176.724, 0.2, None),
        (266.839, 5.02, 1.48749),
        (-367.239, 1.64, None),
        (111.257, 7.17, 1.48749),  # 15
        (-635.462, 0.2, None),
        (68.146, 6.3, 1.5924),
        (169.079, d18, None),
        (38.382, 1.0, 1.816),
        (18.697, 4.39, None),  # 20
        (79.975, 1.5, 1.816),
        (40.524, 3.0, None),
        (-41.208, 1.0, 1.816),
        (26.445, d24, None),
        (37.335, 3.41, 1.84665),  # 25
        (-210.053, d26, None),
        (-25.746, 1.0, 1.7725),
        (36.775, 2.37, 1.80517),
        (-317.275, d29, None),
        (0.0, 2.0, None),  # 30
        (129.631, 4.34, 1.53171),
        (-38.394, 0.2, None),
        (68.165, 3.31, 1.48749),
        (-113.371, 0.2, None),
        (40.037, 5.97, 1.48749),  # 35
        (-44.857, 1.7, 1.8348),
        (64.334, 39.0, None),
        (146.669, 4.17, 1.51454),
        (-47.782, 0.15, None),
        (24.206, 7.48, 1.48749),  # 40
        (-46.326, 1.5, 1.8348),
        (18.812, 2.63, None),
        (31.465, 7.8, 1.5168),
        (-20.919, 1.5, 1.816),
        (545.847, 0.15, None),  # 45
        (44.6, 7.54, 1.51823),
        (-24.599, 1.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, d50, None),  # 50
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
