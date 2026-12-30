"""Zoom lens, 11 elements, 20.32 to 30.536 mm, f/2.1 to 3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21
    1: (18.641, 14.89424),
    2: (2.758, 21.276),
}


def rows(d6, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (42.243, 1.5, 1.6935),  # 1
        (15.697, 5.118, None),
        (17.879, 2.251, 1.69895),
        (33.97, 1.353, None),
        (-108.969, 2.3, 1.62299),  # 5
        (57.546, d6, None),
        (330.2, 1.5, 1.84666),
        (40.666, 2.794, 1.7725),
        (-59.947, 0.366, None),
        (34.395, 2.071, 1.834),  # 10
        (79.699, 0.2, None),
        (15.959, 5.777, 1.804),
        (81.623, 1.734, None),
        (320.194, 1.4, 1.84666),
        (15.011, 2.271, None),  # 15
        (22.816, 1.4, 1.7552),
        (12.512, 3.584, None),
        (21.008, 3.665, 1.8061),
        (-41.448, 0.752, None),
        (-18.387, 2.0, 1.62004),  # 20
        (-27.652, d21, None),  # 21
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
print(json.dumps(out))
