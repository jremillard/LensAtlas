"""Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.69 to 1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (9.639, 2.7, 1.5, 2.0, 1.921157),
    2: (4.56, 7.779, 1.581, 1.919, 1.920743),
    3: (1.0, 11.339, 1.905, 1.595, 1.920683),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (22.523, 1.3, 1.84666),  # 1
        (16.313, 1.4, None),
        (22.834, 4.0, 1.713),
        (-73.034, d4, None),
        (-74.054, 1.0, 1.713),  # 5
        (8.398, 1.9, None),
        (8.527, 2.2, 1.84666),
        (9.738, d8, None),
        (0.0, d9, None),
        (10.039, 3.8, 1.78831),  # 10
        (-27.952, 1.7, None),
        (-11.342, 3.1, 1.84666),
        (11.656, 0.9, None),
        (103.09, 2.8, 1.78831),
        (-13.056, 0.1, None),  # 15
        (12.383, 3.7, 1.7725),
        (-1026.032, d17, None),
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
