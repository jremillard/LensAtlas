"""Zoom lens, 10 elements, 77.85 to 192.21 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d19
    1: (1.224, 16.5, 50.181205),
    2: (60.247, 7.477, 50.164949),
    3: (76.309, 1.415, 50.146869),
}


def rows(d4, d9, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (116.88, 2.4, 1.80518),  # 1
        (64.39, 0.5, None),
        (66.42, 8.64, 1.65844),
        (-425.98, d4, None),
        (391.44, 1.45, 1.63854),  # 5
        (64.59, 1.32, None),
        (-52.41, 1.45, 1.6935),
        (28.01, 2.64, 1.84666),
        (75.38, d9, None),
        (198.86, 2.0, 1.6935),  # 10
        (-132.94, 0.15, None),
        (43.64, 6.0, 1.66672),
        (-32.6, 1.5, 1.84666),
        (-217.27, 1.0, None),
        (0.0, 27.15, None),  # 15
        (109.56, 2.79, 1.58904),
        (-114.36, 17.35, None),
        (-24.67, 3.39, 1.62299),
        (-44.22, d19, None),  # 19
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
