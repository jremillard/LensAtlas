"""Zoom lens, 15 elements, 25.7 to 73 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d16, d21, d26
    1: (31.908, 4.542, 8.969, 40.673482),
    2: (12.109, 10.517, 5.856, 47.004779),
    3: (1.221, 19.425, 1.528, 56.130486),
}


def rows(d9, d16, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (94.156, 1.6, 1.67003),  # 1
        (33.236, 7.8, None),
        (220.768, 4.4, 1.755),
        (-128.656, 0.1, None),
        (99.691, 1.4, 1.6968),  # 5
        (45.897, 4.7, None),
        (-110.865, 1.3, 1.755),
        (25.117, 5.5, 1.84666),
        (78.553, d9, None),
        (99.482, 2.3, 1.713),  # 10
        (-161.832, 0.1, None),
        (76.169, 0.9, 1.84666),
        (20.565, 5.0, 1.755),
        (445.917, 0.1, None),
        (29.76, 3.7, 1.62041),  # 15
        (-364.194, d16, None),
        (-83.25, 1.8, 1.84666),
        (-25.292, 0.9, 1.713),
        (57.893, 2.3, None),
        (-32.375, 0.9, 1.6968),  # 20
        (435.585, d21, None),
        (-235.012, 3.1, 1.6968),
        (-24.932, 0.1, None),
        (121.076, 7.5, 1.58913),
        (-15.903, 1.0, 1.834),  # 25
        (-58.017, d26, None),  # 26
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
