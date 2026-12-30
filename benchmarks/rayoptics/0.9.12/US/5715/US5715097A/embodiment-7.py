"""Zoom lens, 10 elements, 41 to 78 mm, f/3.5 to 5.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18, d20
    1: (25.33128, 4.99987, 44.414882),
    2: (12.15658, 15.99237, 44.415778),
    3: (1.99968, 32.11467, 44.417439),
}


def rows(d6, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (68.8469, 1.6, 1.65844),  # 1
        (18.6778, 8.3, None),
        (-68.8979, 1.1, 1.6968),
        (129.2316, 0.5, None),
        (35.5473, 3.3, 1.69895),  # 5
        (417.8897, d6, None),
        (24.5488, 3.8, 1.6228),
        (-39.0, 1.0, 1.72342),
        (-298.9188, 1.0, None),
        (19.9715, 1.0, 1.7552),  # 10
        (14.7779, 8.69867, None),
        (0.0, 0.5, None),
        (15.6193, 4.0, 1.54813),
        (117.4072, 1.0, None),
        (-127.1742, 6.0, 1.7495),  # 15
        (16.0323, 1.5, None),
        (30.3911, 4.5, 1.67003),
        (-68.1296, d18, None),
        (76.4014, 1.5, 1.64),
        (54.2347, d20, None),  # 20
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
