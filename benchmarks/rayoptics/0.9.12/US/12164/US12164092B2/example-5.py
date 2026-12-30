"""Zoom lens, 22 elements, 103 to 388 mm, f/4.59 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20, d25, d32, d36, d40
    1: (1.5, 26.202, 5.5, 9.179, 14.731, 7.36, 57.552626),
    2: (50.5, 14.386, 17.316, 4.963, 11.709, 4.659, 67.477858),
    3: (81.5, 1.5, 30.202, 1.5, 1.743, 1.413, 84.111334),
}


def rows(d6, d14, d20, d25, d32, d36, d40):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (129.5995, 6.062, 1.59349),  # 1
        (614.9271, 0.1, None),
        (127.5358, 2.7, 1.65412),
        (64.1007, 2.128, None),
        (64.0911, 11.515, 1.43385),  # 5
        (-2299.1104, d6, None),
        (558.7848, 3.286, 1.75575),
        (-100.1309, 1.4, 1.8044),
        (157.1701, 3.331, None),
        (-153.6457, 1.4, 1.713),  # 10
        (39.9817, 3.229, 1.90366),
        (87.8619, 3.616, None),
        (-196.606, 1.4, 1.49782),
        (122.6029, d14, None),
        (85.8569, 4.906, 1.43384),  # 15
        (-69.5367, 0.1, None),
        (71.187, 5.093, 1.5186),
        (-75.5884, 1.3, 1.834),
        (-510.2295, 11.417, None),
        (0.0, d20, None),  # 20
        (-45.2131, 1.4, 1.80518),
        (-121.6262, 1.55, None),
        (-74.431, 1.3, 1.603),
        (31.5335, 6.569, 1.72342),
        (-79.1164, d25, None),  # 25
        (-104.2422, 2.504, 1.95375),
        (-49.0857, 0.1, None),
        (90.0325, 5.941, 1.5186),
        (-30.7008, 1.3, 1.85478),
        (-177.1216, 0.15, None),  # 30
        (52.9732, 2.238, 1.801),
        (111.5019, d32, None),
        (62.1432, 1.3, 1.883),
        (27.1976, 3.783, None),
        (-86.2972, 2.081, 1.78472),  # 35
        (-47.3129, d36, None),
        (-49.837, 1.3, 1.755),
        (69.3637, 0.933, None),
        (50.8477, 3.544, 1.6727),
        (-166.1967, d40, None),  # 40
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
