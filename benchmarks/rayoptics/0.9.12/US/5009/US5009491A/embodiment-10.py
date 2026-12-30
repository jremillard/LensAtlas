"""Zoom lens, 10 elements, 10.2 to 29.4 mm, f/1.43 to 2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.51  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (37.826, 1.0, 0.3070624),
    2: (20.37, 6.671, 0.3069983),
    3: (2.2, 23.686, 0.3064577),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-76.342, 1.3, 1.6935),  # 1
        (19.137, 2.9, 1.80518),
        (35.913, d3, None),
        (-82.466, 1.0, 1.80518),
        (36.972, 3.1, 1.691),  # 5
        (-31.7, 0.1, None),
        (28.563, 2.5, 1.691),
        (-147.799, d8, None),
        (0.0, 5.0, 1.5168),
        (0.0, 1.2, None),  # 10
        (0.0, 1.4, None),
        (7.573, 3.0, 1.805),
        (12.151, 0.9, None),
        (48.218, 1.8, 1.7569),
        (5.659, 2.2, None),  # 15
        (19.107, 2.6, 1.6935),
        (-18.0212, 2.0, None),
        (0.0, 8.5, 1.45851),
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
