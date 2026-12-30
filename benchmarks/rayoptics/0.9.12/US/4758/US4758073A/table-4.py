"""Zoom lens, 14 elements, 72.132 to 203.786 mm, f/2.89 to 4.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d25
    1: (2.5, 37.49, 39.06314),
    2: (10.692, 15.947, 52.5752),
    3: (14.468, 0.5, 64.8474),
}


def rows(d5, d11, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (58.324, 3.0, 1.785),  # 1
        (39.608, 12.0, 1.487),
        (-175.64, 0.1, None),
        (61.445, 4.3, 1.487),
        (258.513, d5, None),  # 5
        (-491.316, 3.4, 1.834),
        (-59.685, 1.8, 1.773),
        (37.576, 6.21, None),
        (-40.656, 1.8, 1.64),
        (41.069, 4.4, 1.805),  # 10
        (364.418, d11, None),
        (115.149, 3.8, 1.487),
        (-135.833, 0.1, None),
        (63.229, 3.6, 1.589),
        (222.51, 0.1, None),  # 15
        (47.681, 7.7, 1.487),
        (-59.094, 2.2, 1.805),
        (981.386, 6.7, None),
        (0.0, 19.258, None),
        (251.278, 4.1, 1.603),  # 20
        (-57.139, 14.178, None),
        (-25.51, 2.2, 1.834),
        (-120.287, 0.2, None),
        (321.054, 2.4, 1.762),
        (-160.611, d25, None),  # 25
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
