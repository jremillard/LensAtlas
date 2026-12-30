"""Zoom lens, 19 elements, 39.2 to 291.8 mm, f/4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d22, d25, d33
    1: (5.7, 30.97, 6.78, 28.76, 98.933895),
    2: (37.05, 15.98, 22.72, 14.86, 126.490576),
    3: (59.68, 0.08, 34.23, 4.83, 146.392329),
}


def rows(d5, d14, d22, d25, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (168.82, 3.5, 1.72047),  # 1
        (76.48, 12.5, 1.497),
        (-268.11, 0.1, None),
        (65.02, 7.0, 1.497),
        (233.44, d5, None),  # 5
        (98.0, 2.0, 1.883),
        (25.6, 7.0, None),
        (-65.55, 3.0, 1.84666),
        (-57.44, 1.5, 1.883),
        (80.59, 1.2, None),  # 10
        (44.7, 6.7, 1.84666),
        (-42.89, 1.4, None),
        (-31.86, 1.5, 1.883),
        (563.26, d14, None),
        (0.0, 0.08, None),  # 15
        (97.14, 4.0, 1.697),
        (4286.86, 0.1, None),
        (198.44, 4.0, 1.6516),
        (-17285.65, 0.1, None),
        (192.56, 7.0, 1.60729),  # 20
        (-32.4, 2.0, 1.80518),
        (-80.87, d22, None),
        (-169.9, 5.0, 1.92286),
        (-55.82, 1.8, 1.883),
        (110.41, d25, None),  # 25
        (-227.44, 9.0, 1.62299),
        (-32.86, 2.1, 1.883),
        (-63.32, 0.1, None),
        (268.52, 7.0, 1.51823),
        (-80.88, 0.1, None),  # 30
        (74.74, 2.0, 1.80518),
        (46.72, 8.5, 1.60311),
        (214.01, d33, None),  # 33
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
