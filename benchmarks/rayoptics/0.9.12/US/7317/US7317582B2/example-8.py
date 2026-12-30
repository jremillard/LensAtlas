"""Projection lens, 16 elements, 15.37 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.76  # no value depends on it

POSITIONS = {  # d12, d18, d33, d35
    1: (76.418, 29.981, 3.978, 9.845471),
    2: (75.318, 31.08, 3.45, 9.850086),
    3: (75.018, 31.381, 3.299, 9.851145),
}


def rows(d12, d18, d33, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (103.779, 5.8, 1.78472),  # 1
        (65.775, 18.1, None),
        (158.849, 4.4, 1.497),
        (75.613, 14.5, None),
        (405.447, 12.8, 1.58913),  # 5
        (-163.568, 1.0, None),
        (294.509, 3.5, 1.497),
        (60.801, 13.8, None),
        (-396.87, 3.5, 1.497),
        (85.754, 1.0, None),  # 10
        (51.094, 12.2, 1.7495),
        (66.005, d12, None),
        (14684.672, 5.3, 1.618),
        (38.696, 1.0, None),
        (51.369, 12.0, 1.71736),  # 15
        (109.984, 21.8, None),
        (226.742, 4.3, 1.497),
        (126.175, d18, None),
        (0.0, 15.6, None),
        (80.27, 6.6, 1.64769),  # 20
        (1067.34, 18.5, None),
        (-414.593, 8.0, 1.497),
        (-37.826, 1.0, None),
        (-37.398, 3.5, 1.6968),
        (-77.336, 31.0, None),  # 25
        (100.586, 5.1, 1.834),
        (65.686, 1.9, None),
        (114.898, 11.0, 1.4565),
        (-31.889, 0.2, None),
        (-31.868, 3.2, 1.834),  # 30
        (-74.308, 0.2, None),
        (158.251, 8.7, 1.497),
        (-62.224, d33, None),
        (0.0, 93.5, 1.5168),
        (0.0, d35, None),  # 35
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
