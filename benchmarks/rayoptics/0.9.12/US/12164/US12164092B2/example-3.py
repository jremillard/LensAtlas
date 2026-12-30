"""Zoom lens, 22 elements, 103 to 388.04 mm, f/4.62 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d19, d20, d25, d32, d36, d40
    1: (1.5, 40.113, 15.131, 4.0, 7.071, 16.596, 12.489, 39.904699),
    2: (54.472, 28.747, 19.545, 4.0, 3.711, 10.398, 7.935, 60.880505),
    3: (81.5, 1.5, 28.671, 17.8, 1.89, 1.5, 1.392, 82.571521),
}


def rows(d6, d14, d19, d20, d25, d32, d36, d40):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (114.7306, 6.02, 1.59349),  # 1
        (328.7987, 8.0, None),
        (134.2907, 2.7, 1.65412),
        (68.5106, 0.4, None),
        (68.485, 10.473, 1.43385),  # 5
        (2324.1739, d6, None),
        (323.8481, 2.841, 1.75575),
        (-129.6662, 1.4, 1.801),
        (155.4044, 3.304, None),
        (-195.861, 1.4, 1.741),  # 10
        (45.3342, 2.982, 1.95),
        (89.5106, 1.864, None),
        (103.6818, 1.4, 1.755),
        (84.0486, d14, None),
        (108.2974, 4.023, 1.49782),  # 15
        (-112.3609, 0.1, None),
        (71.6226, 5.604, 1.5168),
        (-96.4853, 1.4, 1.90265),
        (866.0985, d19, None),
        (0.0, d20, None),  # 20
        (-48.634, 1.4, 1.94594),
        (-61.5868, 0.1, None),
        (-86.2958, 1.3, 1.58144),
        (30.0588, 3.766, 1.74077),
        (233.802, d25, None),  # 25
        (-1417.5127, 2.93, 1.95),
        (-52.0872, 0.1, None),
        (75.8091, 4.852, 1.48749),
        (-33.5749, 1.3, 1.84666),
        (-568.4074, 0.1, None),  # 30
        (52.7691, 1.961, 1.801),
        (87.4282, d32, None),
        (64.2901, 1.3, 1.90265),
        (27.5581, 3.197, None),
        (-131.848, 2.204, 1.71736),  # 35
        (-49.6017, d36, None),
        (-58.2336, 1.3, 1.741),
        (50.5745, 0.1, None),
        (41.9718, 3.372, 1.74077),
        (3274.1766, d40, None),  # 40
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
