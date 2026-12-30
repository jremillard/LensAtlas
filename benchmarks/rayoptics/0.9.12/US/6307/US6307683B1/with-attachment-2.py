"""Zoom lens, 27 elements, 8.22 to 164.41 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.41  # no value depends on it

POSITIONS = {  # d10, d18, d21, d53
    1: (0.802, 46.882, 5.531, 0.1279666),
    2: (31.639, 12.104, 9.472, 0.1269303),
    3: (46.36, 6.107, 0.748, 0.119088),
}


def rows(d10, d18, d21, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (-142.579, 2.127, 1.80518),  # 1
        (174.496, 5.024, None),
        (0.0, 6.946, 1.43387),
        (-104.915, 0.098, None),
        (241.507, 6.709, 1.43387),  # 5
        (-180.138, 6.366, None),
        (105.317, 8.067, 1.56907),
        (-257.218, 0.098, None),
        (54.729, 5.269, 1.816),
        (111.186, d10, None),  # 10
        (46.269, 0.655, 1.834),
        (12.04, 5.817, None),
        (-52.555, 0.655, 1.8348),
        (34.693, 1.162, None),
        (21.761, 4.017, 1.84665),  # 15
        (-41.755, 0.565, None),
        (-27.326, 0.655, 1.7725),
        (67.582, d18, None),
        (-23.182, 0.655, 1.755),
        (35.351, 2.029, 1.84665),  # 20
        (0.0, d21, None),
        (0.0, 1.62, None),
        (144.426, 4.132, 1.55671),
        (-31.731, 0.098, None),
        (130.345, 2.774, 1.58913),  # 25
        (-1773.082, 0.098, None),
        (47.466, 5.801, 1.51824),
        (-30.085, 1.023, 1.804),
        (-419.733, 1.5, None),
        (-708.0, 3.0, 1.5018),  # 30
        (-125.0, 1.0, 1.52864),
        (-650.0, 0.2, None),
        (49.485, 4.0, 1.50996),
        (-49.928, 4.773, None),
        (-45.0, 2.0, 1.81468),  # 35
        (-430.0, 4.727, None),
        (38.8, 2.0, 1.81437),
        (28.2, 3.0, None),
        (363.645, 2.078, 1.51824),
        (-84.47, 0.098, None),  # 40
        (38.957, 1.023, 1.8348),
        (16.895, 5.776, 1.51742),
        (-201.143, 3.764, None),
        (-33.666, 1.064, 1.834),
        (29.213, 5.416, 1.48749),  # 45
        (-52.422, 0.098, None),
        (134.87, 2.307, 1.48749),
        (-80.608, 0.098, None),
        (44.455, 6.136, 1.48749),
        (-31.202, 9.769, None),  # 50
        (0.0, 33.0, 1.58267),
        (0.0, 13.2, 1.51633),
        (0.0, d53, None),  # 53
    ]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["f_front"] = focal_length(build(table[29:34]))
out["f_rear"] = focal_length(build(table[34:38]))
print(json.dumps(out))
