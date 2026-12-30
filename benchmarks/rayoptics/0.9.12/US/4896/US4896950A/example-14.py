"""Zoom lens, 19 elements, 36 to 295 mm, f/4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d22, d25, d33
    1: (3.0, 33.7, 4.6, 30.4, 96.799049),
    2: (37.2, 16.6, 22.0, 15.3, 126.940629),
    3: (60.0, 0.5, 33.6, 5.2, 147.019669),
}


def rows(d5, d14, d22, d25, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (174.39, 3.5, 1.72047),  # 1
        (76.27, 12.5, 1.497),
        (-273.75, 0.1, None),
        (67.21, 7.0, 1.497),
        (296.0, d5, None),  # 5
        (103.18, 2.0, 1.883),
        (26.17, 7.0, None),
        (-69.01, 3.0, 1.84666),
        (-57.11, 1.5, 1.883),
        (82.56, 1.2, None),  # 10
        (43.4, 6.7, 1.84666),
        (-44.79, 1.4, None),
        (-32.44, 1.5, 1.883),
        (319.64, d14, None),
        (0.0, 1.09, None),  # 15
        (148.74, 4.0, 1.6968),
        (-149.34, 0.1, None),
        (76.08, 4.0, 1.60311),
        (208.42, 0.1, None),
        (1000.0, 5.0, 1.62299),  # 20
        (-39.13, 3.0, 1.84666),
        (-109.54, d22, None),
        (-199.38, 5.0, 1.92286),
        (-47.67, 1.8, 1.883),
        (98.86, d25, None),  # 25
        (-174.67, 9.0, 1.62299),
        (-31.16, 2.5, 1.883),
        (-59.63, 0.1, None),
        (328.43, 7.0, 1.51823),
        (-73.26, 0.1, None),  # 30
        (62.31, 2.0, 1.84666),
        (40.08, 8.0, 1.6516),
        (115.3, d33, None),  # 33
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
