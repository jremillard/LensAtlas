"""Zoom lens, 15 elements, 8.62 to 67.1 mm, f/1.23 to 1.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.43  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (1.0, 24.497, 6.291, 8.612771),
    2: (19.038, 5.173, 7.577, 8.611675),
    3: (26.288, 3.5, 2.0, 8.609255),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (94.387, 1.9, 1.80518),  # 1
        (39.688, 8.9, 1.5168),
        (-133.487, 0.1, None),
        (35.911, 6.2, 1.713),
        (165.613, d5, None),  # 5
        (198.986, 0.9, 1.7725),
        (14.756, 3.7, None),
        (-22.942, 0.9, 1.713),
        (14.799, 3.5, 1.80518),
        (1145.304, d10, None),  # 10
        (-19.862, 0.9, 1.805),
        (-125.775, d12, None),
        (-107.517, 3.1, 1.713),
        (-26.741, 0.1, None),
        (42.021, 3.3, 1.713),  # 15
        (-300.84, 2.5, None),
        (0.0, 6.5, None),
        (32.312, 4.2, 1.58913),
        (-111.816, 3.3, None),
        (-22.999, 1.3, 1.80518),  # 20
        (-74.994, 9.1, None),
        (71.998, 4.1, 1.713),
        (-32.871, 0.1, None),
        (18.932, 1.0, 1.78472),
        (10.635, 2.4, None),  # 25
        (12.253, 4.0, 1.61762),
        (54.315, 5.0, None),
        (0.0, 4.0, 1.5168),
        (0.0, d29, None),  # 29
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
