"""Zoom lens, 15 elements, 35.8 to 77.64 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d15, d21, d28
    1: (18.26, 39.45, 7.07, 13.17, 41.022938),
    2: (22.67, 13.78, 14.07, 8.09, 46.098111),
    3: (17.75, 2.44, 21.07, 3.01, 51.161933),
}


def rows(d4, d8, d15, d21, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (791.76, 2.62, 1.80518),  # 1
        (-1937.16, 0.2, None),
        (112.86, 2.1, 1.713),
        (51.4, d4, None),
        (-317.21, 2.0, 1.7725),  # 5
        (44.52, 0.6, None),
        (43.29, 3.5, 1.84666),
        (75.72, d8, None),
        (78.89, 1.2, 1.84666),
        (31.34, 7.2, 1.55963),  # 10
        (-78204.1, 0.15, None),
        (52.3, 6.0, 1.6516),
        (-104.66, 0.15, None),
        (43.06, 3.3, 1.6516),
        (95.4, d15, None),  # 15
        (0.0, 1.5, None),
        (-134.01, 3.0, 1.84666),
        (-33.45, 1.2, 1.60311),
        (102.01, 2.0, None),
        (-44.08, 1.4, 1.60311),  # 20
        (63.77, d21, None),
        (723.38, 5.3, 1.55963),
        (-26.94, 1.5, 1.80518),
        (-31.98, 0.15, None),
        (97.49, 5.0, 1.713),  # 25
        (-48.3, 2.5, None),
        (-32.1, 1.35, 1.84666),
        (-125.97, d28, None),  # 28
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
