"""Zoom lens, 10 elements, 102 to 195 mm, f/5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d14, d18
    1: (2.5, 23.818, 27.705, 36.397513),
    2: (28.451, 10.887, 14.685, 49.420854),
    3: (48.024, 4.0, 2.0, 62.105873),
}


def rows(d5, d9, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (58.312, 2.0, 1.84666),  # 1
        (41.648, 4.0, 1.618),
        (358.341, 0.15, None),
        (53.394, 2.5, 1.5168),
        (71.383, d5, None),  # 5
        (-65.392, 1.5, 1.6968),
        (58.163, 0.432, None),
        (55.616, 2.5, 1.75),
        (165.908, d9, None),
        (323.18, 2.0, 1.5168),  # 10
        (-53.138, 0.15, None),
        (71.196, 3.0, 1.5168),
        (-33.634, 1.1, 1.80518),
        (-69.513, d14, None),
        (-154.652, 2.835, 1.75),  # 15
        (-32.059, 0.883, None),
        (-28.858, 1.8, 1.7725),
        (47.672, d18, None),  # 18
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
