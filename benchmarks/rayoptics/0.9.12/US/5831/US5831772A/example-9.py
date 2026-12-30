"""Zoom lens, 10 elements, 39 to 104.28 mm, f/3.6 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (3.0, 10.43, 7.069411),
    2: (7.39, 4.7, 25.32691),
    3: (14.94, 1.09, 47.792665),
}


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (66.17, 1.5, 1.84666),  # 1
        (39.5, 0.5, None),
        (25.68, 2.5, 1.48749),
        (-541.1, d4, None),
        (0.0, 2.0, None),  # 5
        (-15.25, 1.0, 1.48749),
        (16.84, 7.3, 1.56138),
        (-27.57, 3.9, None),
        (-103.35, 1.8, 1.48749),
        (-24.73, 0.12, None),  # 10
        (42.11, 4.9, 1.48749),
        (-14.02, 1.1, 1.84666),
        (-26.27, d13, None),
        (-40.85, 2.9, 1.84666),
        (-19.98, 0.12, None),  # 15
        (-28.65, 1.3, 1.6968),
        (134.83, 5.5, None),
        (-14.91, 1.5, 1.713),
        (-77.88, d19, None),  # 19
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
