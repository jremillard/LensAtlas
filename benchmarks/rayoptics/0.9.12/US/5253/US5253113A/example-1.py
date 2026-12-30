"""Zoom lens, 13 elements, 5.15 to 14.55 mm, f/1.6 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d9, d14, d18, d23, d25
    1: (11.12, 14.94, 2.74, 14.26, 2.0, 10.54374),
    2: (17.55, 1.6, 9.65, 7.35, 8.91, 10.54083),
    3: (12.69, 1.86, 14.25, 2.75, 13.51, 10.53517),
}


def rows(d6, d9, d14, d18, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (78.46, 4.0, 1.834),  # 1
        (302.45, 0.15, None),
        (22.06, 1.7, 1.7725),
        (12.31, 7.38, None),
        (33.74, 1.5, 1.7725),  # 5
        (14.64, d6, None),
        (-23.08, 0.8, 1.7725),
        (13.93, 2.5, 1.84666),
        (288.32, d9, None),
        (47.32, 0.8, 1.84666),  # 10
        (11.74, 4.2, 1.53172),
        (-78.41, 0.15, None),
        (21.47, 3.5, 1.6968),
        (-30.91, d14, None),
        (0.0, 2.2, None),  # 15
        (-31.65, 0.8, 1.7725),
        (10.69, 2.8, 1.76182),
        (26.57, d18, None),
        (34.9, 3.4, 1.6968),
        (-27.08, 0.15, None),  # 20
        (20.34, 5.2, 1.60311),
        (-16.31, 0.8, 1.84666),
        (-295.97, d23, None),
        (0.0, 6.0, 1.51633),
        (0.0, d25, None),  # 25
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
