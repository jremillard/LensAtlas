"""Zoom lens, 7 elements, 5.6 to 21 mm, f/3.01 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d12, d14, d16
    1: (21.24, 3.87, 4.76, 0.501504),
    2: (3.41, 18.96, 3.87, 0.502309),
    3: (1.98, 23.22, 3.62, 0.491799),
}


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (39.307, 1.7, 1.6935),  # 1
        (5.346, 3.04, None),
        (8.995, 1.85, 1.84666),
        (13.65, d4, None),
        (0.0, 0.7, None),  # 5
        (14.756, 2.15, 1.712995),
        (-57.854, 0.1, None),
        (6.551, 2.45, 1.603112),
        (-15.543, 1.65, 1.8061),
        (5.411, 1.62, None),  # 10
        (44.972, 1.6, 1.772499),
        (-22.392, d12, None),
        (19.832, 1.6, 1.517417),
        (-35.146, d14, None),
        (0.0, 0.81, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
