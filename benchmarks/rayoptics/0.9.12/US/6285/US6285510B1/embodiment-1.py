"""Zoom lens, 23 elements, 8.3 to 120.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.42  # no value depends on it

POSITIONS = {  # d10, d20, d23
    1: (0.49, 47.64, 3.63),
    2: (33.18, 10.65, 7.92),
    3: (46.29, 4.26, 1.21),
}


def rows(d10, d20, d23):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-170.779, 2.25, 1.80609),  # 1
        (110.551, 2.74, None),
        (114.702, 15.3, 1.43387),
        (-107.381, 8.22, None),
        (203.571, 7.44, 1.43387),  # 5
        (-262.185, 0.12, None),
        (107.163, 8.58, 1.497),
        (-388.986, 0.12, None),
        (53.779, 5.9, 1.71299),
        (111.589, d10, None),  # 10
        (42.48, 0.8, 1.88299),
        (16.051, 4.03, None),
        (-320.728, 0.78, 1.816),
        (27.919, 2.71, None),
        (-253.522, 6.91, 1.76182),  # 15
        (-12.577, 1.0, 1.788),
        (174.388, 0.12, None),
        (27.935, 7.22, 1.51741),
        (-17.164, 1.0, 1.788),
        (-111.467, d20, None),  # 20
        (-27.569, 0.83, 1.75699),
        (34.813, 3.11, 1.80517),
        (-491.581, d23, None),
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
