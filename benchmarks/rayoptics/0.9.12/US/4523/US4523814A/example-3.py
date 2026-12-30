"""Zoom lens, 15 elements, 28.799 to 132 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d17, d28
    1: (0.804, 15.195, 16.603, 39.084823),
    2: (15.06, 8.75, 10.798, 51.401073),
    3: (28.638, 2.795, 3.736, 73.830107),
    4: (43.895, 1.999, 0.8, 55.920405),
}


def rows(d6, d13, d17, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (442.23, 2.0, 1.84666),  # 1
        (64.265, 0.66, None),
        (67.343, 8.8, 1.883),
        (2219.557, 0.15, None),
        (62.922, 6.3, 1.816),  # 5
        (215.088, d6, None),
        (79.83, 1.6, 1.883),
        (17.527, 5.96, None),
        (-132.071, 2.0, 1.83481),
        (35.927, 0.1, None),  # 10
        (25.661, 7.41, 1.71736),
        (-17.565, 1.5, 1.83481),
        (134.848, d13, None),
        (29.523, 1.5, 1.84666),
        (27.524, 2.0, None),  # 15
        (47.276, 2.23, 1.83481),
        (464.51, d17, None),
        (25.241, 7.44, 1.72916),
        (-59.424, 1.6, None),
        (-31.754, 8.43, 1.84666),  # 20
        (-14.981, 1.3, 1.7618),
        (39.641, 2.2, None),
        (-181.678, 3.23, 1.83481),
        (-39.108, 0.2, None),
        (47.277, 10.06, 1.48749),  # 25
        (-23.66, 1.0, None),
        (-18.441, 1.6, 1.883),
        (-54.267, d28, None),  # 28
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
print(json.dumps(out))
