"""Zoom lens, 17 elements, 36.03 to 196.06 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d23, d29, d33
    1: (1.838, 27.533, 13.49, 1.621, 41.71529),
    2: (31.599, 14.994, 8.546, 19.073, 41.71528),
    3: (50.29, 2.734, 6.866, 32.063, 41.73943),
}


def rows(d5, d13, d23, d29, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (338.0421, 2.29, 1.80518),  # 1
        (80.1411, 7.98, 1.603),
        (-206.9613, 0.2, None),
        (61.7301, 4.86, 1.72),
        (161.6993, d5, None),  # 5
        (139.3636, 1.42, 1.804),
        (19.3118, 5.0216, None),
        (-48.5652, 1.39, 1.788),
        (104.6611, 0.1905, None),
        (36.8874, 4.7, 1.84666),  # 10
        (-63.2261, 1.7, None),
        (-33.1461, 1.39, 1.7725),
        (742.7624, d13, None),
        (0.0, 0.9524, None),
        (68.2937, 4.7662, 1.61272),  # 15
        (-52.0579, 0.19, None),
        (69.9822, 5.8049, 1.51742),
        (-33.1947, 1.2981, 1.7552),
        (13967.1813, 1.4146, None),
        (31.1511, 4.9697, 1.53172),  # 20
        (163.1427, 8.7098, None),
        (-96.9439, 1.6674, 1.79952),
        (47.796, d23, None),
        (22894.428, 3.75, 1.51454),
        (-41.8145, 0.2, None),  # 25
        (71.2165, 7.2557, 1.51742),
        (-27.6015, 1.2368, None),
        (-24.8181, 1.46, 1.834),
        (-71.2266, d29, None),
        (220.962, 3.55, 1.5927),  # 30
        (-93.2497, 0.135, None),
        (-81.3107, 2.14, 1.7859),
        (1098.844, d33, None),  # 33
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
