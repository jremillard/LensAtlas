"""Zoom lens, 6 elements, 13.3 to 25.5 mm, f/2.86 to 3.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.67  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (20.995, 0.01, 9.281846),
    2: (12.627, 2.628, 9.281801),
    3: (2.6, 8.643, 9.280942),
}


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (48.752, 1.6, 1.713),  # 1
        (10.551, 2.7, None),
        (11.175, 2.8, 1.80518),
        (13.124, d4, None),
        (12.695, 3.0, 1.7725),  # 5
        (-32.583, 1.2, None),
        (0.0, 2.3, None),
        (-9.351, 3.0, 1.74),
        (11.386, 1.2, None),
        (24.481, 3.9, 1.7725),  # 10
        (-10.83, d11, None),
        (0.0, 15.168, 1.5168),
        (0.0, d13, None),  # 13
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
