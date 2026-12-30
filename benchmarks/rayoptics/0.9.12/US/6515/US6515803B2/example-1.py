"""Zoom projection lens, 13 elements, 29 to 40 mm, f/1.63 to 1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d11, d12, d17, d26
    1: (5.829, 0.3, 23.958, 1.236, 2.602, 7.032956),
    2: (9.91, 6.226, 13.951, 0.853, 2.984, 7.122195),
    3: (17.311, 11.994, 0.782, 0.818, 3.019, 7.106118),
}


def rows(d4, d8, d11, d12, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (153.003, 2.5, 1.618),  # 1
        (42.883, 11.333, None),
        (-96.953, 2.5, 1.5168),
        (125.189, d4, None),
        (-247.485, 4.879, 1.744),  # 5
        (-70.699, 9.207, None),
        (59.32, 8.0, 1.62041),
        (27240.533, d8, None),
        (170.088, 2.5, 1.7552),
        (58.331, 8.0, 1.62041),  # 10
        (-142.242, d11, None),
        (0.0, d12, None),
        (27.381, 6.979, 1.7552),
        (-37.647, 2.5, 1.71736),
        (22.052, 7.283, None),  # 15
        (-26.094, 2.5, 1.7552),
        (103.577, d17, None),
        (-152.78, 2.5, 1.7552),
        (60.448, 8.0, 1.62041),
        (-34.999, 0.3, None),  # 20
        (194.513, 6.253, 1.6935),
        (-51.377, 0.3, None),
        (42.53, 6.541, 1.618),
        (0.0, 2.0, None),
        (0.0, 27.0, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
