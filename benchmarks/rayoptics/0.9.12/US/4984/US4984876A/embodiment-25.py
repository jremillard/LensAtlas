"""Zoom lens, 8 elements, 24.7 to 10.2 mm, f/1.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (14.241, 2.8, 1.8, 2.0, 0.111587),
    2: (6.096, 10.945, 1.179, 2.621, 0.111881),
    3: (1.0, 16.041, 1.6, 2.2, 0.11235),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (26.712, 1.3, 1.84666),  # 1
        (17.301, 1.3, None),
        (18.791, 3.95, 1.713),
        (-236.859, d4, None),
        (-59.993, 1.0, 1.713),  # 5
        (9.509, 1.7, None),
        (9.73, 2.4, 1.84666),
        (11.661, d8, None),
        (0.0, d9, None),
        (-383.646, 2.2, 1.7725),  # 10
        (-18.476, 0.1, None),
        (8.892, 3.0, 1.7725),
        (-188.536, 0.5, None),
        (-37.863, 4.1, 1.80518),
        (6.559, 1.2, None),  # 15
        (20.685, 2.8, 1.78831),
        (-23.562, d17, None),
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
