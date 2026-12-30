"""Zoom lens, 6 elements, 13.2 to 25.7 mm, f/2.86 to 3.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.66  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (18.919, 0.5, 8.427225),
    2: (11.006, 2.866, 8.425859),
    3: (1.7, 8.282, 8.423513),
}


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (75.425, 1.4, 1.713),  # 1
        (11.596, 2.5, None),
        (12.059, 3.0, 1.80518),
        (14.575, d4, None),
        (11.785, 2.9, 1.78831),  # 5
        (-34.242, 1.5, None),
        (-12.257, 2.2, 1.74),
        (12.172, 1.1, None),
        (33.407, 2.7, 1.78831),
        (-12.467, 1.0, None),  # 10
        (0.0, d11, None),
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
