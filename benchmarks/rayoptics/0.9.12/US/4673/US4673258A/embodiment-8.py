"""Zoom lens, 11 elements, 102 to 195 mm, f/5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d17, d21
    1: (2.5, 24.0, 29.734, 36.430033),
    2: (36.594, 9.5, 16.148, 50.013121),
    3: (60.512, 4.0, 3.1, 63.06017),
}


def rows(d5, d9, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (82.373, 2.0, 1.84666),  # 1
        (58.973, 3.5, 1.618),
        (488.563, 0.15, None),
        (55.294, 2.5, 1.618),
        (66.038, d5, None),  # 5
        (-73.867, 1.5, 1.62041),
        (55.236, 0.436, None),
        (54.613, 2.5, 1.80518),
        (124.396, d9, None),
        (82.422, 1.888, 1.61762),  # 10
        (-101.898, 0.15, None),
        (41.437, 2.162, 1.61762),
        (1153.747, 0.642, None),
        (-123.026, 4.036, 1.80518),
        (41.513, 5.056, None),  # 15
        (108.871, 2.198, 1.62588),
        (-58.09, d17, None),
        (-95.262, 3.0, 1.64769),
        (-29.916, 1.767, None),
        (-27.9, 1.8, 1.7425),  # 20
        (128.009, d21, None),  # 21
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
