"""Zoom lens, 10 elements, 248 to 258 mm, f/11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d16, d18
    1: (1.72, 1.72, 215.0148),
    2: (20.585, 20.585, 201.5864),
}


def rows(d2, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (67.1, 4.63, 1.54625),  # 1
        (75.254, d2, None),
        (85.9, 3.45, 1.53933),
        (69.173, 2.41, None),
        (53.785, 8.94, 1.68641),  # 5
        (-144.61, 2.63, 1.63306),
        (42.326, 2.9, None),
        (59.235, 5.29, 1.61725),
        (88.855, 6.62, None),
        (-88.855, 5.29, 1.61725),  # 10
        (-59.235, 2.9, None),
        (-42.326, 2.63, 1.63306),
        (144.61, 8.94, 1.68641),
        (-53.785, 2.41, None),
        (-69.173, 3.45, 1.53933),  # 15
        (-85.9, d16, None),
        (-75.254, 4.63, 1.54625),
        (-67.1, d18, None),  # 18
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
