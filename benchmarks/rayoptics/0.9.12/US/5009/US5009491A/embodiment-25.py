"""Zoom lens, 12 elements, 9.75 to 28 mm, f/1 to 1.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.49  # no value depends on it

POSITIONS = {  # d5, d11, d22
    1: (34.451, 1.5, 0.8016236),
    2: (16.757, 7.898, 0.8016531),
    3: (1.5, 23.742, 0.8013432),
}


def rows(d5, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-220.226, 1.2, 1.691),  # 1
        (40.648, 1.9, None),
        (-76.846, 1.2, 1.691),
        (35.765, 3.0, 1.7552),
        (609.632, d5, None),  # 5
        (175.792, 1.1, 1.80518),
        (68.334, 3.7, 1.713),
        (-40.497, 0.1, None),
        (30.884, 4.6, 1.713),
        (-47.6, 1.1, 1.80518),  # 10
        (684.894, d11, None),
        (0.0, 1.5, None),
        (10.95, 5.0, 1.7725),
        (10.541, 2.5, None),
        (-31.836, 2.1, 1.7569),  # 15
        (10.543, 2.3, None),
        (311.799, 2.1, 1.713),
        (-17.104, 0.1, None),
        (17.886, 3.0, 1.713),
        (-23.997, 1.0, None),  # 20
        (0.0, 8.5, 1.45851),
        (0.0, d22, None),  # 22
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
