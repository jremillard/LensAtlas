"""Zoom lens, 7 elements, 39.2 to 102 mm, f/4.6 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (14.04, 8.653018),
    2: (8.03, 30.151092),
    3: (4.3, 64.915535),
}


def rows(d7, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (19.281, 2.38, 1.56732),  # 1
        (59.527, 1.47, None),
        (-22.688, 2.99, 1.835),
        (10.85, 9.0, 1.63854),
        (-27.173, 0.1, None),  # 5
        (31.164, 3.83, 1.48749),
        (-21.004, d7, None),
        (-35.612, 2.85, 1.58144),
        (-15.663, 2.7, None),
        (-14.677, 1.5, 1.7725),  # 10
        (-88.065, 3.31, None),
        (-13.779, 1.5, 1.48749),
        (-35.118, d13, None),  # 13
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
