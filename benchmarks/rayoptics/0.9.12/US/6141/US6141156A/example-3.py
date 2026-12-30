"""Zoom lens, 17 elements, 82 to 390 mm, f/4.6 to 5.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d18, d20, d25, d28
    1: (3.55769, 29.77245, 5.38839, 35.8148, 26.94979, 40.961325),
    2: (42.06526, 16.29086, 18.86999, 23.98529, 17.40487, 62.335506),
    3: (60.99685, 3.46892, 31.69193, 30.39364, 2.21634, 71.11498),
}


def rows(d5, d13, d18, d20, d25, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (116.6051, 3.7, 1.805182),  # 1
        (77.6888, 11.8, 1.49782),
        (-478.2821, 0.2, None),
        (136.6895, 5.9, 1.49782),
        (3925.6664, d5, None),  # 5
        (-249.6323, 3.5, 1.805182),
        (-56.1648, 1.8, 1.796681),
        (176.8033, 3.8451, None),
        (-103.0599, 1.7, 1.64),
        (40.1106, 3.7, 1.80384),  # 10
        (109.4269, 4.3226, None),
        (-164.2816, 2.0, 1.796681),
        (358.1137, d13, None),
        (69.1313, 4.3, 1.48749),
        (-183.9573, 0.2, None),  # 15
        (60.8107, 4.6, 1.48749),
        (-153.82, 2.0, 1.58144),
        (620.0448, d18, None),
        (-57.5125, 2.5, 1.48749),
        (-119.7637, d20, None),  # 20
        (135.7912, 5.3, 1.48749),
        (-31.2472, 1.5, 1.805182),
        (-57.4114, 0.2, None),
        (55.5339, 3.2, 1.48749),
        (-924.8084, d25, None),  # 25
        (-71.1892, 1.5, 1.796681),
        (24.9264, 4.4, 1.805182),
        (91.433, d28, None),  # 28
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
