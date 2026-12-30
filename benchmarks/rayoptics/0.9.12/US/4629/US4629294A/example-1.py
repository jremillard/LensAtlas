"""Zoom lens, 16 elements, 36 to 101.52 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d27, d31
    1: (1.486, 17.339, 8.0, 43.530005),
    2: (14.982, 7.894, 3.95, 55.085648),
    3: (23.671, 1.162, 1.993, 60.67972),
}


def rows(d5, d13, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (126.567, 2.4, 1.80518),  # 1
        (54.048, 8.12, 1.62299),
        (-212.429, 0.1, None),
        (36.051, 3.97, 1.60311),
        (68.695, d5, None),  # 5
        (73.638, 1.3, 1.883),
        (15.05, 4.54, None),
        (-33.082, 1.2, 1.834),
        (62.238, 0.1, None),
        (30.3, 4.43, 1.84666),  # 10
        (-26.31, 1.22, None),
        (-19.835, 1.2, 1.834),
        (-65.13, d13, None),
        (0.0, 1.0, None),
        (434.453, 1.83, 1.7725),  # 15
        (-135.149, 0.1, None),
        (49.867, 1.88, 1.713),
        (202.354, 0.1, None),
        (31.388, 6.15, 1.6968),
        (-22.35, 1.54, 1.8061),  # 20
        (210.093, 2.1, None),
        (674.739, 1.79, 1.84666),
        (29.493, 1.2, None),
        (382.767, 1.78, 1.72342),
        (-112.961, 1.87, None),  # 25
        (-172.025, 1.85, 1.72342),
        (-45.51, d27, None),
        (888.558, 3.09, 1.62299),
        (-33.529, 5.58, None),
        (-28.631, 1.4, 1.8061),  # 30
        (-50.991, d31, None),  # 31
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
