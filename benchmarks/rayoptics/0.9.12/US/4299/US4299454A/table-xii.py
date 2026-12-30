"""Zoom lens, 14 elements, 25.5 to 105 mm, f/3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d24
    1: (0.1, 31.93, 39.35074),
    2: (6.64, 16.07, 52.85303),
    3: (45.2, 0.39, 68.52725),
}


def rows(d5, d12, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (343.179, 4.0, 1.805),  # 1
        (87.924, 9.5, 1.691),
        (-412.177, 0.15, None),
        (72.251, 4.5, 1.804),
        (145.982, d5, None),  # 5
        (68.558, 2.0, 1.834),
        (19.481, 8.0, None),
        (-91.032, 2.0, 1.834),
        (41.216, 4.69, None),
        (40.739, 7.7, 1.762),  # 10
        (-19.592, 2.0, 1.834),
        (-689.714, d12, None),
        (35.503, 1.5, 1.805),
        (22.13, 6.5, 1.713),
        (-538.122, 0.15, None),  # 15
        (41.92, 4.0, 1.713),
        (526.965, 2.7, None),
        (-37.06, 1.5, 1.57),
        (47.131, 5.29, None),
        (-103.372, 4.0, 1.623),  # 20
        (-26.839, 6.33, None),
        (60.673, 10.0, 1.488),
        (-18.358, 1.8, 1.834),
        (-73.946, d24, None),  # 24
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
