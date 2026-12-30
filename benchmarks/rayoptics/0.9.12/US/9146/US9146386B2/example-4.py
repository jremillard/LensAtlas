"""Zoom lens, 17 elements, 30 to 107 mm, f/4.3 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7, d12, d31, d37
    1: (2.18046, 1.36173, 10.22924, 14.27431, 0.499773),
    2: (12.93514, 2.36263, 5.55622, 18.55389, 0.499578),
    3: (16.90794, 1.36173, 0.69846, 27.87955, 0.499018),
}


def rows(d5, d7, d12, d31, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (80.5887, 2.5, 1.51823),  # 1
        (-125.6437, 0.1, None),
        (30.135, 1.1, 1.7847),
        (20.1659, 4.4, 1.49782),
        (774.6747, d5, None),  # 5
        (-139.0822, 1.0, 1.741),
        (23.4929, d7, None),
        (-37.1938, 1.0, 1.741),
        (13.3906, 2.2, 1.84666),
        (-5477.8456, 1.2, None),  # 10
        (-19.5048, 1.0, 1.741),
        (-523.1128, d12, None),
        (0.0, 1.42558, None),
        (64.7705, 1.9, 1.5168),
        (-26.6175, 3.85828, None),  # 15
        (29.3621, 3.465, 1.49782),
        (-15.1957, 1.1, 1.801),
        (-62.0277, 0.1, None),
        (13.2921, 3.0, 1.51742),
        (-105.3128, 2.0, None),  # 20
        (-155.6218, 1.1, 1.84666),
        (30.9418, 2.1, 1.48749),
        (-75.8545, 2.5029, None),
        (106.3359, 2.0, 1.80518),
        (-15.0924, 0.5, 1.8044),  # 25
        (15.0522, 1.4, None),
        (0.0, 2.0046, None),
        (21.252, 2.1, 1.64769),
        (-26.3195, 1.1, None),
        (-10.1531, 1.0, 1.795),  # 30
        (-24.9104, d31, None),
        (0.0, 0.5, 1.5168),
        (0.0, 4.6, None),
        (0.0, 1.87, 1.5168),
        (0.0, 0.3, None),  # 35
        (0.0, 0.7, 1.5168),
        (0.0, d37, None),  # 37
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
