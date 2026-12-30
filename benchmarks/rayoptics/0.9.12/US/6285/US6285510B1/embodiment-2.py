"""Zoom lens, 23 elements, 8.3 to 120.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.42  # no value depends on it

POSITIONS = {  # d10, d20, d23
    1: (0.48, 50.01, 4.18),
    2: (34.78, 12.09, 7.8),
    3: (48.63, 4.93, 1.11),
}


def rows(d10, d20, d23):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-147.183, 2.25, 1.80609),  # 1
        (136.906, 2.97, None),
        (154.976, 13.76, 1.43387),
        (-102.979, 8.11, None),
        (158.046, 8.88, 1.43387),  # 5
        (-230.94, 0.12, None),
        (100.141, 8.46, 1.497),
        (-609.028, 0.12, None),
        (54.859, 5.23, 1.71299),
        (100.273, d10, None),  # 10
        (50.686, 0.8, 1.88299),
        (13.819, 5.09, None),
        (-574.995, 0.78, 1.816),
        (40.116, 1.8, None),
        (460.766, 7.28, 1.76182),  # 15
        (-12.577, 1.0, 1.788),
        (132.119, 0.12, None),
        (26.369, 4.56, 1.51823),
        (-51.103, 1.0, 1.78589),
        (355.096, d20, None),  # 20
        (-25.605, 0.83, 1.75699),
        (33.701, 3.2, 1.80517),
        (-379.002, d23, None),
        (0.0, 2.19, None),
        (0.0, 4.73, 1.54814),  # 25
        (-28.382, 0.85, None),
        (1340.036, 3.25, 1.58913),
        (-793.647, 0.25, None),
        (86.071, 6.7, 1.48749),
        (-25.988, 1.25, 1.88299),  # 30
        (-59.841, 35.0, None),
        (-3608.125, 5.55, 1.497),
        (-36.522, 0.12, None),
        (76.68, 5.32, 1.48749),
        (-33.992, 1.3, 1.834),  # 35
        (143.387, 2.2, None),
        (53.351, 6.88, 1.48749),
        (-45.874, 1.25, 1.8348),
        (-82.899, 0.12, None),
        (111.106, 6.11, 1.48749),  # 40
        (-4752.247, 0.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),
        (0.0, 10.83, None),  # 44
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
