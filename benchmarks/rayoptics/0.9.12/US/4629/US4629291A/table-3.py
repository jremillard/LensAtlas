"""Zoom lens, 14 elements, 28.8 to 131 mm, f/3.35 to 4.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d18, d27
    1: (0.59, 22.505, 14.738, 50.838),
    2: (14.896, 13.453, 9.485, 61.441),
    3: (26.611, 6.794, 4.428, 71.438),
    4: (35.526, 1.4, 0.908, 76.395),
}


def rows(d6, d13, d18, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (117.991, 2.457, 1.805),  # 1
        (54.142, 0.5, None),
        (52.81, 8.745, 1.487),
        (-235.507, 0.098, None),
        (46.387, 3.994, 1.669),  # 5
        (109.182, d6, None),
        (78.065, 1.572, 1.834),
        (17.446, 5.632, None),
        (-63.185, 2.6, 1.487),
        (-27.228, 0.6, None),  # 10
        (-24.362, 1.179, 1.607),
        (18.665, 3.9, 1.805),
        (103.807, d13, None),
        (0.0, 0.984, None),
        (54.492, 3.184, 1.834),  # 15
        (-151.054, 1.05, None),
        (-34.038, 1.818, 1.785),
        (-59.328, d18, None),
        (42.022, 5.795, 1.541),
        (-71.425, 0.098, None),  # 20
        (81.622, 13.049, 1.517),
        (-23.616, 1.209, 1.805),
        (40.481, 2.0, None),
        (-146.646, 2.5, 1.622),
        (-38.272, 0.197, None),  # 25
        (120.413, 2.5, 1.785),
        (-124.605, d27, None),  # 27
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
