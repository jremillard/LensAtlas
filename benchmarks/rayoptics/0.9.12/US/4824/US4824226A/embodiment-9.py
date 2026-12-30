"""Zoom lens, 16 elements, 10.2 to 58.2 mm, f/1.65 to 2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.51  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (1.0, 18.795, 5.332, 7.61075),
    2: (12.009, 6.909, 6.209, 7.610033),
    3: (18.927, 4.5, 1.7, 7.610238),
}


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (58.88512, 1.3, 1.80518),  # 1
        (26.62308, 5.0, 1.67),
        (-339.86208, 0.1, None),
        (32.52744, 3.3, 1.67),
        (144.51131, d5, None),  # 5
        (34.46516, 0.8, 1.7725),
        (11.88443, 2.4, None),
        (-15.41852, 0.8, 1.713),
        (11.33338, 3.0, 1.80518),
        (174.68456, d10, None),  # 10
        (-19.0436, 0.9, 1.805),
        (-121.38771, d12, None),
        (289.67329, 3.5, 1.5168),
        (-22.11, 0.1, None),
        (51.52945, 3.0, 1.5168),  # 15
        (-53.31625, 0.2, None),
        (0.0, 5.0, 1.5168),
        (0.0, 1.5, None),
        (0.0, 2.0, None),
        (23.38174, 3.8, 1.713),  # 20
        (1029.52683, 2.1, None),
        (-24.94138, 0.8, 1.80741),
        (-255.50616, 7.3, None),
        (51.57606, 4.0, 1.6935),
        (-33.78966, 0.48, None),  # 25
        (24.04665, 0.8, 1.80518),
        (11.31374, 3.14, None),
        (16.4923, 3.8, 1.72),
        (132.83665, 5.14, None),
        (0.0, 5.5, 1.5168),  # 30
        (0.0, d31, None),  # 31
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
