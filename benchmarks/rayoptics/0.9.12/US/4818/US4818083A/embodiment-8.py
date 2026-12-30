"""Zoom lens, 12 elements, 12 to 72 mm, f/1.2 to 1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.62  # no value depends on it

POSITIONS = {  # d6, d11, d18, d23, d27
    1: (1.0, 32.772, 27.473, 3.607, 6.717876),
    2: (19.71, 14.062, 24.446, 6.634, 6.71711),
    3: (32.772, 1.0, 28.08, 3.0, 6.718674),
}


def rows(d6, d11, d18, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (151.7233, 1.5, 1.80518),  # 1
        (59.3632, 0.08, None),
        (60.4104, 7.1, 1.60311),
        (-195.3134, 0.15, None),
        (42.4112, 4.9, 1.6968),  # 5
        (126.825, d6, None),
        (74.3595, 1.0, 1.834),
        (16.6897, 6.9, None),
        (-21.4114, 1.0, 1.6779),
        (26.0921, 3.9, 1.84666),  # 10
        (-132.3403, d11, None),
        (1504.2944, 2.5, 1.834),
        (-64.568, 0.15, None),
        (65.3163, 3.0, 1.7725),
        (-152.087, 1.3, None),  # 15
        (-44.1309, 1.2, 1.84666),
        (-299.795, 1.7, None),
        (0.0, d18, None),
        (403.8921, 3.3, 1.7725),
        (-47.6736, 0.15, None),  # 20
        (33.1981, 6.3, 1.6968),
        (-31.7379, 1.2, 1.84666),
        (3541.3418, d23, None),
        (0.0, 14.0, 1.51633),
        (0.0, 1.0, None),  # 25
        (0.0, 6.0, 1.51633),
        (0.0, d27, None),  # 27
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
