"""Zoom lens, 8 elements, 85 to 80.54 mm, f/2.9 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (11.61, 14.09, 2.1, 38.981687),
    2: (11.61, 1.0, 3.78, 50.408879),
    3: (2.89, 16.8, 2.1, 38.975048),
}


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (61.341, 6.0, 1.618),  # 1
        (-2681.074, 0.07, None),
        (43.585, 4.18, 1.618),
        (125.938, 3.07, None),
        (-1567.212, 1.4, 1.67722),  # 5
        (50.625, d6, None),
        (0.0, 3.18, None),
        (-33.811, 1.03, 1.54141),
        (46.885, 2.75, None),
        (-62.036, 2.06, 1.7725),  # 10
        (-37.69, 0.07, None),
        (51.724, 6.26, 1.5924),
        (-42.63, d13, None),
        (-120.794, 4.89, 1.7725),
        (-31.503, d15, None),  # 15
        (-27.51, 1.17, 1.66672),
        (1066.2, d17, None),  # 17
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
