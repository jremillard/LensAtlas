"""Zoom lens, 21 elements, 9.5 to 123.5 mm, f/1.7 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.47  # no value depends on it

POSITIONS = {  # d8, d15, d18, d39
    1: (1.14, 51.42, 4.5, 8.276686),
    2: (33.14, 14.28, 9.64, 8.272975),
    3: (51.98, 3.24, 1.84, 8.259229),
}


def rows(d8, d15, d18, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (2416.35, 2.5, 1.81265),  # 1
        (132.4, 2.3, None),
        (184.73, 12.65, 1.43496),
        (-156.08, 13.84, None),
        (98.12, 11.61, 1.49845),  # 5
        (-307.33, 0.5, None),
        (61.69, 6.19, 1.69979),
        (129.64, d8, None),
        (599.24, 1.0, 1.88814),
        (24.1, 3.67, None),  # 10
        (-120.24, 0.8, 1.82017),
        (123.78, 3.51, None),
        (-22.87, 0.8, 1.77621),
        (39.63, 4.62, 1.85501),
        (-42.35, d15, None),  # 15
        (-32.8, 0.9, 1.82017),
        (48.63, 3.32, 1.85501),
        (-300.67, d18, None),
        (0.0, 1.91, None),
        (12579.43, 5.1, 1.70559),  # 20
        (-34.16, 0.1, None),
        (118.95, 6.39, 1.51678),
        (-29.86, 1.4, 1.83945),
        (-128.11, 0.1, None),
        (52.29, 8.51, 1.52032),  # 25
        (-27.92, 1.5, 1.82017),
        (811.08, 20.04, None),
        (-546.1, 6.51, 1.51825),
        (-37.49, 0.15, None),
        (191.65, 1.5, 1.83932),  # 30
        (31.05, 6.8, 1.48915),
        (-246.48, 0.15, None),
        (215.34, 6.68, 1.51825),
        (-34.23, 1.4, 1.83932),
        (-86.47, 0.15, None),  # 35
        (53.33, 5.4, 1.48915),
        (-95.33, 3.4, None),
        (0.0, 50.0, 1.51825),
        (0.0, d39, None),  # 39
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
