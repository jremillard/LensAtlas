"""Zoom lens, 22 elements, 51.502 to 145.42 mm, f/2.91 to 2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d20, d24
    1: (2.0, 13.902263, 28.647879, 2.855558),
    2: (17.229381, 10.757307, 16.378636, 3.040376),
    3: (32.458762, 2.438708, 9.578497, 2.929733),
}


def rows(d7, d15, d20, d24):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (115.728, 2.0, 1.71736),  # 1
        (57.177, 6.0, 1.497),
        (168.831, 0.1, None),
        (82.396, 6.0, 1.497),
        (-6384.608, 0.1, None),  # 5
        (69.687, 6.0, 1.497),
        (744.56, d7, None),
        (0.0, 4.91, 1.90366),
        (-37.381, 1.0, 1.7433),
        (39.774, 4.765, None),  # 10
        (-134.522, 1.0, 1.7725),
        (26.664, 4.23, 1.84666),
        (299.189, 2.57, None),
        (-30.012, 1.0, 1.7725),
        (203.866, d15, None),  # 15
        (-914.054, 3.0, 1.7725),
        (-58.6, 0.1, None),
        (254.982, 5.2, 1.62299),
        (-32.053, 1.0, 1.92286),
        (-63.148, d20, None),  # 20
        (33.611, 5.15, 1.497),
        (1189.073, 0.1, None),
        (47.09, 3.5, 1.7725),
        (76.039, d24, None),
        (0.0, 8.5, None),  # 25
        (0.0, 3.87, 1.80518),
        (-35.83, 0.9, 1.64769),
        (157.603, 2.983, None),
        (-109.445, 1.0, 1.70154),
        (32.631, 2.244, None),  # 30
        (55.779, 2.71, 1.54814),
        (-147.432, 0.1, None),
        (168.218, 5.69, 1.497),
        (-18.611, 1.0, 1.84666),
        (-89.552, 6.432, None),  # 35
        (56.171, 4.23, 1.84666),
        (-60.741, 0.767, None),
        (-41.703, 1.5, 1.7725),
        (-14883.511, 27.6433, None),
        (0.0, 2.8, 1.5168),  # 40
        (0.0, 1.0, None),  # 41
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
