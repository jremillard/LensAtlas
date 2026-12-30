"""Zoom lens, 21 elements, 9 to 126 mm, f/1.7 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 22
EPD = 0.45  # no value depends on it

POSITIONS = {  # d10, d18, d21, d42
    1: (0.87, 47.13, 5.4, 8.246857),
    2: (20.41, 24.68, 8.31, 8.241913),
    3: (33.61, 9.9, 9.88, 8.249128),
    4: (42.44, 3.42, 7.54, 8.236768),
    5: (46.93, 5.49, 0.98, 8.222436),
}


def rows(d10, d18, d21, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (-409.82, 2.5, 1.76168),  # 1
        (131.7, 3.86, None),
        (226.86, 7.89, 1.43985),
        (-210.28, 0.2, None),
        (185.11, 6.65, 1.43985),  # 5
        (-432.14, 7.25, None),
        (97.28, 9.98, 1.49845),
        (-296.46, 0.2, None),
        (58.15, 5.98, 1.73234),
        (116.22, d10, None),  # 10
        (82.5, 0.8, 1.88814),
        (16.69, 4.85, None),
        (-60.39, 0.8, 1.82017),
        (44.25, 2.55, None),
        (29.5, 4.52, 1.826),  # 15
        (-51.57, 0.94, None),
        (-30.92, 0.8, 1.77621),
        (123.22, d18, None),
        (-28.08, 0.9, 1.76077),
        (44.63, 2.37, 1.85501),  # 20
        (-788.03, d21, None),
        (0.0, 1.1, None),
        (219.42, 3.26, 1.70558),
        (-59.63, 0.2, None),
        (126.0, 2.15, 1.50349),  # 25
        (1747.85, 0.2, None),
        (86.13, 6.25, 1.50349),
        (-26.0, 1.3, 1.80811),
        (-71.32, 28.0, None),
        (58.16, 6.02, 1.48915),  # 30
        (-41.51, 0.2, None),
        (-85.39, 1.4, 1.83932),
        (33.66, 6.06, 1.50014),
        (-118.13, 0.2, None),
        (70.99, 6.52, 1.48915),  # 35
        (-26.37, 1.4, 1.83945),
        (-72.54, 0.2, None),
        (46.43, 4.12, 1.60548),
        (-350.11, 4.1, None),
        (0.0, 30.0, 1.60718),  # 40
        (0.0, 16.2, 1.51825),
        (0.0, d42, None),  # 42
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
