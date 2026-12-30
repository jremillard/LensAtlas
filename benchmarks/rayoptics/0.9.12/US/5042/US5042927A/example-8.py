"""Zoom lens, 11 elements, 82.8 to 193.03 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d11, d17, d21
    1: (1.73, 23.04, 0.44, 19.95, 39.839213),
    2: (28.9, 12.99, 9.72, 10.67, 49.125799),
    3: (43.16, 4.7, 19.59, 0.8, 58.968401),
}


def rows(d4, d8, d11, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (55.55, 1.8, 1.80518),  # 1
        (39.55, 0.44, None),
        (43.11, 5.0, 1.6516),
        (-885.45, d4, None),
        (-58.48, 1.0, 1.801),  # 5
        (23.07, 1.0, None),
        (25.36, 2.9, 1.84666),
        (429.18, d8, None),
        (-132.23, 1.0, 1.84666),
        (74.5, 4.3, 1.51118),  # 10
        (-26.97, d11, None),
        (36.82, 3.3, 1.54814),
        (-107.9, 1.4, None),
        (-30.82, 1.0, 1.84666),
        (-47.37, 0.15, None),  # 15
        (-66.99, 2.5, 1.51118),
        (-35.35, d17, None),
        (-129.57, 2.4, 1.80518),
        (-32.59, 1.0, None),
        (-30.77, 1.0, 1.7725),  # 20
        (38.87, d21, None),  # 21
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
