"""Zoom lens, 10 elements, 39 to 62 mm, f/3.5 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d16, d18
    1: (2.0, 6.807, 12.776, 11.504674),
    2: (16.192, 2.84, 3.028, 25.218981),
}


def rows(d5, d8, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (65.765, 1.5, 1.84666),  # 1
        (32.919, 3.3, 1.6968),
        (81.801, 0.15, None),
        (21.854, 3.7, 1.6968),
        (41.983, d5, None),  # 5
        (-56.377, 1.1, 1.6968),
        (23.449, 1.7, 1.84666),
        (61.159, d8, None),
        (-739.579, 2.137, 1.7725),
        (-44.632, 0.15, None),  # 10
        (20.429, 1.75, 1.7725),
        (-168.967, 0.55, None),
        (-25.806, 0.8, 1.75),
        (25.777, 3.176, None),
        (413.929, 2.94, 1.8075),  # 15
        (-21.059, d16, None),
        (-28.941, 1.8, 1.7725),
        (806.731, d18, None),  # 18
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
