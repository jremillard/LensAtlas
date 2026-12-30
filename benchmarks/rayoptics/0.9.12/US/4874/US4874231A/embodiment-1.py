"""Zoom lens, 21 elements, 12.8 to 67.5 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 25  # not given in the patent
EPD = 0.64  # no value depends on it

POSITIONS = {  # d13, d20, d22, d24
    1: (0.629, 66.296, 12.426, 6.598),
    2: (48.012, 5.582, 17.256, 15.098),
    3: (61.783, 5.812, 13.255, 5.098),
}


def rows(d13, d20, d22, d24):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (339.738, 3.4, 1.62287),  # 1
        (108.122, 20.0, None),
        (-249.753, 2.5, 1.62287),
        (141.674, 1.0, None),
        (122.834, 8.0, 1.86954),  # 5
        (213.054, 9.351, None),
        (317.399, 3.3, 1.86954),
        (109.776, 23.5, 1.49926),
        (-133.088, 0.2, None),
        (125.476, 13.7, 1.59527),  # 10
        (-472.357, 0.2, None),
        (77.994, 11.8, 1.49926),
        (324.018, d13, None),
        (107.528, 1.2, 1.61992),
        (22.959, 11.2, None),  # 15
        (-106.622, 1.2, 1.6254),
        (51.368, 1.6, None),
        (35.182, 16.7, 1.6553),
        (-25.804, 1.2, 1.748),
        (182.729, d20, None),  # 20
        (-43.137, 1.5, 1.72342),
        (-120.634, d22, None),
        (-65.472, 4.0, 1.86954),
        (-47.715, d24, None),
        (63.154, 12.5, 1.60718),  # 25
        (-39.449, 2.0, 1.80824),
        (-143.65, 10.0, None),
        (-52.49, 2.0, 1.69978),
        (142.269, 11.0, None),
        (215.187, 10.0, 1.51872),  # 30
        (-51.841, 0.2, None),
        (236.399, 10.0, 1.52037),
        (-112.413, 0.2, None),
        (142.608, 2.5, 1.81267),
        (38.435, 13.5, 1.49926),  # 35
        (-285.137, 0.2, None),
        (42.377, 8.5, 1.52037),
        (135.289, 5.0, None),
        (0.0, 18.5, 1.51872),
        (0.0, 50.5, 1.69978),  # 40
        (0.0, 11.89, None),  # 41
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
