"""Zoom lens, 15 elements, 36.22 to 101.35 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d20, d28
    1: (0.6, 16.09, 9.74, 48.03467),
    2: (12.71, 8.95, 4.77, 60.28325),
    3: (22.76, 2.98, 0.68, 73.23525),
}


def rows(d6, d14, d20, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (335.0375, 2.5, 1.7552),  # 1
        (52.8911, 1.5, None),
        (54.215, 7.8, 1.6935),
        (-233.8184, 0.1, None),
        (48.1453, 5.0, 1.58913),  # 5
        (146.3716, d6, None),
        (139.865, 1.5, 1.7725),
        (19.9502, 2.6, None),
        (41.791, 3.5, 1.76182),
        (-35.8369, 1.2, 1.79952),  # 10
        (73.2466, 1.9, None),
        (-33.4276, 1.2, 1.6935),
        (16.3996, 3.5, 1.834),
        (72.524, d14, None),
        (31.6103, 4.1, 1.57135),  # 15
        (-43.9682, 0.11, None),
        (62.3577, 2.4, 1.6935),
        (-129.6336, 1.6, None),
        (-32.0711, 1.2, 1.78472),
        (972.6158, d20, None),  # 20
        (45.6347, 3.4, 1.6968),
        (-54.2344, 4.32, None),
        (-29.1283, 1.2, 1.8061),
        (42.1259, 1.9, None),
        (-100.1755, 3.0, 1.6968),  # 25
        (-27.4404, 0.1, None),
        (360.2235, 2.7, 1.6968),
        (-64.9491, d28, None),  # 28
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
