"""Zoom lens, 15 elements, 12 to 72 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.6  # no value depends on it

POSITIONS = {  # d5, d10, d12, d28
    1: (1.363, 23.598, 7.363, 17.77764),
    2: (16.457, 6.871, 8.997, 17.77713),
    3: (25.74, 5.456, 1.129, 17.77539),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (91.554, 2.0, 1.80518),  # 1
        (42.037, 9.92, 1.58913),
        (-252.835, 0.2, None),
        (36.726, 7.6, 1.62041),
        (156.819, d5, None),  # 5
        (201.467, 0.95, 1.6968),
        (15.045, 4.4, None),
        (-29.076, 0.8, 1.6968),
        (18.313, 3.3, 1.80518),
        (281.742, d10, None),  # 10
        (-20.96, 0.9, 1.58913),
        (-116.907, d12, None),
        (-154.313, 3.0, 1.58913),
        (-27.872, 0.15, None),
        (89.991, 2.3, 1.58913),  # 15
        (-106.526, 4.05, None),
        (21.799, 4.35, 1.5168),
        (-863.583, 0.4, None),
        (48.323, 2.2, 1.5168),
        (133.443, 1.5, None),  # 20
        (-52.37, 1.24, 1.80518),
        (418.104, 11.11, None),
        (202.19, 1.1, 1.80518),
        (19.487, 3.31, None),
        (43.534, 2.8, 1.6968),  # 25
        (-28.974, 0.12, None),
        (16.557, 2.4, 1.6968),
        (29.168, d28, None),  # 28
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
