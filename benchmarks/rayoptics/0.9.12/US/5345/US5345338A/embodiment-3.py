"""Zoom lens of a copying machine, 183.7 to 208 mm, 0.5 to 2 times, 5 lenses. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11
    1: (25.75, 5.28, 12.37, 253.84),
    2: (7.01, 4.84, 5.65, 323.35),
    3: (1.0, 4.7, 3.5, 395.21),
    4: (3.25, 4.57, 9.88, 458.77),
    5: (10.3, 4.17, 29.81, 502.48),
}


def rows(d2, d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-150.0, 3.5, 1.5182),  # 1
        (-547.05, d2, None),
        (43.3, 8.2, 1.691),
        (104.81, d4, None),
        (-141.44, 2.5, 1.5927),  # 5
        (42.07, 3.94, None),
        (0.0, 0.5, None),
        (79.55, 4.5, 1.7435),
        (-95.7, d9, None),
        (202.33, 3.5, 1.5168),  # 10
        (101.65, d11, None),  # 11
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
