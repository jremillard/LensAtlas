"""Zoom lens of a copying machine, 185.8 to 210 mm, 0.5 to 2 times, 5 lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11
    1: (19.16, 6.26, 4.78, 262.04),
    2: (5.43, 5.69, 1.92, 328.72),
    3: (1.0, 5.5, 1.0, 400.14),
    4: (2.37, 5.39, 4.77, 467.01),
    5: (6.63, 5.04, 16.5, 519.48),
}


def rows(d2, d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-142.8, 3.0, 1.5168),  # 1
        (-1002.54, d2, None),
        (47.69, 6.1, 1.72),
        (398.98, d4, None),
        (-152.08, 4.2, 1.6545),  # 5
        (42.71, 5.77, None),
        (0.0, 0.5, None),
        (81.04, 5.0, 1.757),
        (-105.55, d9, None),
        (210.0, 3.0, 1.5168),  # 10
        (80.85, d11, None),  # 11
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
