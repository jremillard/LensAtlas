"""Zoom lens, 16 elements, 29.21 to 103.871 mm, f/3.55 to 4.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d27, d31
    1: (1.0, 16.607, 10.264, 1.1, 36.560476),
    2: (13.184, 7.757, 4.346, 8.013, 46.975636),
    3: (27.587, 1.2, 0.8, 11.796, 60.573372),
}


def rows(d5, d14, d21, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (239.8579, 1.6, 1.84666),  # 1
        (84.9667, 5.7238, 1.48749),
        (-178.5627, 0.15, None),
        (49.0432, 3.5615, 1.6968),
        (136.5761, d5, None),  # 5
        (66.7945, 1.2, 1.7725),
        (17.9224, 4.8367, None),
        (271.0697, 1.2, 1.804),
        (23.0817, 3.0464, 1.80518),
        (121.7144, 2.8045, None),  # 10
        (-27.216, 1.2, 1.7725),
        (91.5955, 0.15, None),
        (56.3743, 2.0791, 1.80518),
        (-106.5854, d14, None),
        (0.0, 0.8, None),  # 15
        (129.8285, 2.2554, 1.6968),
        (-55.9718, 0.15, None),
        (33.027, 2.9989, 1.48749),
        (-298.9479, 2.0526, None),
        (-32.5119, 1.4, 1.80518),  # 20
        (-151.5213, d21, None),
        (50.7501, 3.5766, 1.48749),
        (-56.4758, 0.15, None),
        (33.9266, 4.6296, 1.84666),
        (23.561, 2.8464, None),  # 25
        (524.6992, 2.1416, 1.618),
        (-87.9086, d27, None),
        (-525.8731, 2.9925, 1.7725),
        (-40.4291, 5.6345, None),
        (-22.3283, 1.5, 1.7859),  # 30
        (-39.8536, d31, None),  # 31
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
