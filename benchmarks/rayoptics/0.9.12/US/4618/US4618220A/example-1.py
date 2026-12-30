"""Zoom lens, 13 elements, 103 to 197 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d15, d23
    1: (1.97, 17.8, 4.0, 50.531135),
    2: (17.97, 9.66, 1.47, 50.520527),
    3: (26.21, 1.64, 4.0, 50.517724),
}


def rows(d5, d12, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (109.46, 2.3, 1.80518),  # 1
        (59.49, 7.0, 1.618),
        (-1037.84, 0.15, None),
        (110.78, 4.0, 1.618),
        (-1888.22, d5, None),  # 5
        (-256.99, 2.0, 1.7725),
        (113.61, 5.54, None),
        (-121.66, 3.9, 1.84666),
        (-30.8, 1.5, 1.6968),
        (234.21, 1.86, None),  # 10
        (-55.78, 1.36, 1.6968),
        (199.81, d12, None),
        (126.42, 6.8, 1.6583),
        (-28.53, 1.5, 1.84666),
        (-55.96, d15, None),  # 15
        (0.0, 1.5, None),
        (49.8, 7.0, 1.58904),
        (-87.1, 1.9, 1.841),
        (3540.44, 51.02, None),
        (86.07, 4.0, 1.57845),  # 20
        (-353.4, 5.98, None),
        (-34.68, 2.0, 1.72),
        (-113.86, d23, None),  # 23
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
