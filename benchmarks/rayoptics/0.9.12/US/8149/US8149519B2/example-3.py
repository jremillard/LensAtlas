"""Zoom lens, 21 elements, 35.05 to 70.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 1.0  # no value depends on it

POSITIONS = {  # d17, d25, d39
    1: (2.66886, 33.79186, 41.9556),
    2: (11.27, 19.70349, 47.37693),
    3: (17.98887, 2.03943, 58.22495),
}


def rows(d17, d25, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (144.30739, 2.1, 1.48915),  # 1
        (44.95907, 14.7, None),
        (-101.79557, 3.477, 1.85504),
        (-60.07309, 1.07, None),
        (106.06539, 1.25, 1.77621),  # 5
        (25.21041, 6.93, 1.85504),
        (55.59505, 6.549983, None),
        (-39.84672, 1.35, 1.84106),
        (-53.45983, 1.92, 1.85504),
        (-300.04283, 1.082732, None),  # 10
        (126.31367, 4.55, 1.80811),
        (-74.12813, 0.2, None),
        (112.06933, 1.5, 1.81266),
        (29.93921, 7.965813, 1.69401),
        (-211.28724, 0.2, None),  # 15
        (62.06183, 3.557548, 1.62033),
        (179.49893, d17, None),
        (0.0, 0.734711, None),
        (-116.75407, 1.5, 1.70557),
        (51.00188, 5.248929, None),  # 20
        (-35.5588, 1.5, 1.6052),
        (95.94345, 5.026969, 1.855),
        (-79.51999, 0.955, None),
        (-215.30935, 1.4, 1.81266),
        (-1415.89104, d25, None),  # 25
        (0.0, 0.77338, None),
        (1170.99064, 3.87, 1.49845),
        (-51.65884, 0.137, None),
        (109.27259, 7.3, 1.49845),
        (-36.65351, 1.5, 1.80642),  # 30
        (-140.0929, 0.147, None),
        (40.52229, 4.3, 1.49845),
        (101.45312, 19.7, None),
        (73.60271, 1.35, 1.7231),
        (41.46158, 7.392, None),  # 35
        (128.02039, 3.8, 1.88815),
        (-48.22778, 3.601119, None),
        (-36.88838, 1.375, 1.82017),
        (-98.094, d39, None),  # 39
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
