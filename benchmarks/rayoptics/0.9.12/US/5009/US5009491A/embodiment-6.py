"""Zoom lens, 11 elements, 9.25 to 26.5 mm, f/1.54 to 2.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d3, d8, d21
    1: (34.562, 0.581, 0.2682827),
    2: (15.976, 7.387, 0.2681791),
    3: (3.0, 21.0, 0.2677293),
}


def rows(d3, d8, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-131.37, 1.3, 1.691),  # 1
        (12.85, 3.4, 1.80518),
        (24.139, d3, None),
        (-596.527, 1.0, 1.80518),
        (19.945, 3.4, 1.691),  # 5
        (-46.646, 0.1, None),
        (26.132, 2.7, 1.691),
        (-76.798, d8, None),
        (0.0, 5.0, 1.5168),
        (0.0, 1.0, None),  # 10
        (0.0, 1.4, None),
        (7.06, 2.2, 1.805),
        (9.792, 1.0, None),
        (60.516, 1.8, 1.7569),
        (6.071, 2.3, None),  # 15
        (-18.438, 1.4, 1.6935),
        (-13.658, 0.1, None),
        (13.636, 2.6, 1.6935),
        (-31.908, 2.0, None),
        (0.0, 8.5, 1.45851),  # 20
        (0.0, d21, None),  # 21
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
