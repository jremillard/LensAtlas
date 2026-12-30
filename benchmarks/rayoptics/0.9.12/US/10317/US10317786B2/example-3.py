"""Projection zoom lens, 31 elements, 13.898 to 18.172 mm, f/2.444 to 2.565. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 52
EPD = 0.69  # no value depends on it

POSITIONS = {  # d39, d45, d51, d64
    1: (58.812, 27.797, 3.083, 4.0),
    2: (54.091, 15.546, 11.6, 12.455),
    3: (52.248, 2.0, 17.275, 22.169),
}


def rows(d39, d45, d51, d64):
    """Surfaces 1 to 70: radius (0 is flat), thickness, index."""
    return [
        (103.168, 7.9, 1.6968),  # 1
        (70.921, 11.157, None),
        (85.761, 6.6, 1.80518),
        (60.22, 14.259, None),
        (85.647, 16.232, 1.834),  # 5
        (292.247, 2.192, None),
        (51.982, 3.9, 1.90366),
        (28.0, 10.025, None),
        (60.655, 2.9, 1.84666),
        (25.616, 16.427, None),  # 10
        (-32.708, 1.9, 1.91082),
        (243.416, 13.954, None),
        (-77.913, 5.785, 1.72916),
        (-46.983, 0.3, None),
        (3061.669, 10.903, 1.437),  # 15
        (-41.355, 11.379, None),
        (79.183, 6.988, 1.78472),
        (-217.019, 8.411, None),
        (0.0, 40.0, 1.5168),
        (0.0, 5.588, None),  # 20
        (-36.083, 2.0, 1.90366),
        (96.444, 3.837, None),
        (115.687, 9.233, 1.437),
        (-31.913, 0.3, None),
        (49.975, 9.487, 1.437),  # 25
        (-89.701, 1.738, None),
        (190.681, 2.778, 1.90366),
        (41.106, 2.094, None),
        (38.798, 11.968, 1.437),
        (-80.011, 0.3, None),  # 30
        (69.463, 7.994, 1.497),
        (-131.816, 6.386, None),
        (-38.983, 2.7, 1.60342),
        (50.024, 13.89, None),
        (125.932, 10.45, 1.80518),  # 35
        (-102.854, 30.797, None),
        (60.912, 7.29, 1.80809),
        (94.527, 8.948, None),
        (0.0, d39, None),
        (-166.927, 7.706, 1.90366),  # 40
        (-67.22, 28.584, None),
        (-42.827, 2.5, 1.65844),
        (-144.938, 3.817, None),
        (-65.266, 6.607, 1.6968),
        (-40.277, d45, None),  # 45
        (947.335, 4.924, 1.91082),
        (-95.757, 11.662, None),
        (-43.641, 1.9, 1.80518),
        (-80.17, 1.478, None),
        (-143.575, 4.667, 1.48749),  # 50
        (-43.655, d51, None),
        (0.0, 8.568, None),
        (-38.795, 1.5, 1.72916),
        (68.421, 12.003, None),
        (62.681, 8.842, 1.437),  # 55
        (-44.175, 2.395, None),
        (462.303, 7.386, 1.497),
        (-54.545, 8.797, None),
        (-33.648, 2.2, 1.6968),
        (112.375, 3.781, None),  # 60
        (440.881, 8.115, 1.497),
        (-55.25, 0.712, None),
        (465.977, 9.862, 1.497),
        (-51.998, d64, None),
        (111.804, 7.483, 1.497),  # 65
        (-510.777, 15.376, None),
        (0.0, 85.0, 1.5168),
        (0.0, 5.0, None),
        (0.0, 3.0, 1.48749),
        (0.0, 1.5, None),  # 70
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
