"""Reproduction lens, 6 elements, 168.51 mm, f/6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d11, d13
    1: (4.413, 7.514, 8.922, 3.005, 486.0531),
    2: (1.315, 10.612, 10.612, 1.315, 356.8652),
    3: (3.005, 8.922, 7.514, 4.413, 227.6746),
}


def rows(d2, d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-58.714, 3.417, 1.70154),  # 1
        (-338.595, d2, None),
        (321.739, 10.328, 1.6935),
        (-59.491, d4, None),
        (-41.37, 9.117, 1.7552),  # 5
        (-51.481, 0.558, None),
        (0.0, 0.558, None),
        (51.481, 9.117, 1.7552),
        (41.37, d9, None),
        (59.491, 10.328, 1.6935),  # 10
        (-321.739, d11, None),
        (338.595, 3.417, 1.70154),
        (58.714, d13, None),  # 13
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
