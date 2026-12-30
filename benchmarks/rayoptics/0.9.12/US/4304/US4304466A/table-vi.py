"""Zoom lens, 6 elements, 77.25 to 145 mm, f/3.4 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13
    1: (62.39, 67.64578),
    2: (28.17, 84.23126),
    3: (1.88, 108.1505),
}


def rows(d4, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-246.583, 3.0, 1.806),  # 1
        (47.217, 2.199, None),
        (49.87, 4.11, 1.728),
        (295.575, d4, None),
        (46.962, 6.376, 1.658),  # 5
        (-299.223, 0.2, None),
        (32.687, 6.539, 1.72),
        (98.647, 4.738, None),
        (0.0, 2.5, 1.805),
        (23.887, 4.0, None),  # 10
        (0.0, 26.177, None),
        (91.566, 3.0, 1.603),
        (-276.325, d13, None),  # 13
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
out["f_front"] = None  # this program cannot calculate it
print(json.dumps(out))
