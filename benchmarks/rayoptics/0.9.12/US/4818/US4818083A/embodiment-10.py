"""Zoom lens, 11 elements, 12 to 72 mm, f/1.2 to 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.62  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d24
    1: (1.0, 36.591, 24.419, 3.915, 6.295594),
    2: (21.561, 16.03, 21.834, 6.499, 6.295937),
    3: (36.591, 1.0, 25.333, 3.0, 6.295404),
}


def rows(d5, d10, d15, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (146.6769, 1.5, 1.80518),  # 1
        (59.8399, 9.9, 1.60311),
        (-158.8523, 0.15, None),
        (44.0533, 5.2, 1.6968),
        (89.2553, d5, None),  # 5
        (74.93, 1.0, 1.834),
        (18.2563, 6.3, None),
        (-22.3794, 1.0, 1.6779),
        (28.214, 4.0, 1.84666),
        (-121.1135, d10, None),  # 10
        (151.6487, 4.2, 1.834),
        (-36.0357, 1.0, None),
        (-25.4309, 1.2, 1.84666),
        (-50.7361, 1.6, None),
        (0.0, d15, None),  # 15
        (265.2715, 3.9, 1.7725),
        (-43.6405, 0.15, None),
        (37.655, 7.2, 1.6968),
        (-29.0405, 1.2, 1.84666),
        (-4474.8116, d20, None),  # 20
        (0.0, 14.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 6.0, 1.51633),
        (0.0, d24, None),  # 24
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
