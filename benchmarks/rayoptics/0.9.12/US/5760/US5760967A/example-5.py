"""Zoom lens, 21 elements, 9.5 to 133 mm, f/1.9 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.47  # no value depends on it

POSITIONS = {  # d8, d15, d18, d39
    1: (0.79, 48.77, 3.3, 8.293521),
    2: (29.95, 14.36, 8.55, 8.304153),
    3: (47.39, 3.54, 1.93, 8.366577),
}


def rows(d8, d15, d18, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (724.84, 2.5, 1.81265),  # 1
        (108.23, 2.84, None),
        (143.62, 12.53, 1.43496),
        (-152.05, 12.2, None),
        (87.51, 10.64, 1.49845),  # 5
        (-229.67, 0.15, None),
        (50.93, 5.75, 1.69979),
        (85.79, d8, None),
        (370.85, 1.0, 1.88814),
        (19.78, 3.41, None),  # 10
        (-154.42, 0.8, 1.80811),
        (107.19, 3.56, None),
        (-19.33, 0.8, 1.77621),
        (30.74, 4.36, 1.85501),
        (-38.62, d15, None),  # 15
        (-30.99, 0.9, 1.77621),
        (37.64, 3.35, 1.81265),
        (-466.74, d18, None),
        (0.0, 1.85, None),
        (41537.97, 4.59, 1.72794),  # 20
        (-37.34, 0.1, None),
        (61.38, 6.77, 1.50014),
        (-30.45, 1.4, 1.88814),
        (-97.37, 0.1, None),
        (41.81, 7.56, 1.51356),  # 25
        (-38.58, 1.5, 1.80811),
        (92.95, 15.78, None),
        (201.91, 6.6, 1.48915),
        (-37.26, 0.15, None),
        (-144.87, 1.5, 1.83932),  # 30
        (33.24, 6.64, 1.48915),
        (-91.55, 0.15, None),
        (112.24, 6.9, 1.51314),
        (-32.94, 1.4, 1.83932),
        (-67.83, 0.15, None),  # 35
        (55.78, 5.37, 1.48915),
        (-126.67, 3.4, None),
        (0.0, 55.5, 1.51825),
        (0.0, d39, None),  # 39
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
