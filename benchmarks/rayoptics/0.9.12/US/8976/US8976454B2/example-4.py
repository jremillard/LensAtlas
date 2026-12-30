"""Projection lens, 18 elements, 10 to 15.16 mm, f/2.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.5  # no value depends on it

POSITIONS = {  # d11, d13, d15, d21, d39
    1: (14.009, 4.5432, 22.3053, 1.2112, -0.000216),
    2: (9.5536, 13.8208, 6.6203, 12.074, -0.006791),
    3: (0.6442, 16.9588, 0.4538, 24.0119, -0.019715),
}


def rows(d11, d13, d15, d21, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (44.609, 4.1518, 1.51633),  # 1
        (205.8109, 0.1514, None),
        (31.8049, 1.2719, 1.713),
        (17.5005, 4.6255, None),
        (84.8909, 1.0902, 1.618),  # 5
        (21.0943, 4.3438, None),
        (-64.9333, 0.8479, 1.7725),
        (35.0921, 6.0713, None),
        (257.4667, 1.1568, 1.62588),
        (27.8784, 5.8884, 1.7432),  # 10
        (-34.1683, d11, None),
        (-41.2069, 0.9388, 1.48749),
        (49.3014, d13, None),
        (-56.2615, 1.2113, 1.60342),
        (-43.6332, d15, None),  # 15
        (38.526, 2.8749, 1.48749),
        (-139.518, 0.9084, None),
        (51.452, 1.0205, 1.80518),
        (28.8501, 0.4856, None),
        (34.2926, 3.0963, 1.48749),  # 20
        (-81.487, d21, None),
        (1480.272, 0.7571, 1.618),
        (22.3263, 5.2903, None),
        (0.0, 1.0107, None),
        (26.6157, 1.8762, 1.7552),  # 25
        (278.8295, 19.7493, None),
        (22.6656, 0.6057, 1.804),
        (16.8399, 3.8491, None),
        (40.0569, 3.2467, 1.497),
        (-23.1167, 0.4821, None),  # 30
        (-17.675, 0.5936, 1.834),
        (34.2588, 0.1517, None),
        (39.7228, 3.4865, 1.497),
        (-27.1199, 0.3025, None),
        (38.4529, 4.4873, 1.497),  # 35
        (-21.1982, 6.4763, None),
        (0.0, 35.2799, 1.51633),
        (0.0, 0.9085, 1.50847),
        (0.0, d39, None),  # 39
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
