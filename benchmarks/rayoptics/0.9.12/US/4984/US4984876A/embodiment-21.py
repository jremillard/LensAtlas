"""Zoom lens, 8 elements, 15.8 to 8.2 mm, f/1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (8.398, 2.5, 1.6, 2.0, 0.1229042),
    2: (4.383, 6.515, 1.495, 2.105, 0.1229694),
    3: (1.0, 9.898, 1.727, 1.873, 0.1228177),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (21.317, 1.2, 1.84666),  # 1
        (14.351, 1.2, None),
        (16.766, 4.5, 1.713),
        (-90.68, d4, None),
        (-80.837, 0.9, 1.713),  # 5
        (6.961, 1.5, None),
        (7.082, 2.0, 1.84666),
        (8.12, d8, None),
        (0.0, d9, None),
        (8.607, 3.0, 1.78831),  # 10
        (-19.673, 1.9, None),
        (-7.328, 2.7, 1.84666),
        (12.548, 0.7, None),
        (-159.427, 3.1, 1.78831),
        (-9.046, 0.1, None),  # 15
        (11.398, 3.0, 1.78831),
        (240.408, d17, None),
        (0.0, 8.6, 1.5168),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
