"""Zoom lens, 9 elements, 200 to 400 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d11, d14
    1: (44.1731, 31.23069, 31.01067, 155.193835),
    2: (70.90362, 17.65277, 100.7891, 72.262919),
    3: (74.24344, 5.58476, 150.47905, 31.301249),
}


def rows(d3, d8, d11, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (105.5724, 6.0, 1.593189),  # 1
        (-60.2393, 2.5, 1.749501),
        (-168.7267, d3, None),
        (-116.6589, 3.5, 1.860741),
        (-44.6231, 1.6, 1.51823),  # 5
        (200.6085, 2.4, None),
        (-188.2477, 1.6, 1.6968),
        (50.9322, d8, None),
        (150.9884, 6.5, 1.620409),
        (-130.073, 3.0, 1.860741),  # 10
        (-236.0883, d11, None),
        (193.7822, 8.0, 1.593189),
        (-81.7527, 3.0, 1.860741),
        (-124.1565, d14, None),  # 14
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
