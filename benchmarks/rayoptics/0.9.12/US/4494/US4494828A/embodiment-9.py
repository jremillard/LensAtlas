"""Zoom lens, 15 elements, 35.9 to 102.7 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d19, d27
    1: (1.0, 15.067, 8.155, 53.80021),
    2: (12.505, 8.064, 4.155, 63.79898),
    3: (24.288, 1.501, 1.655, 67.90018),
}


def rows(d5, d14, d19, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (166.667, 2.0, 1.80518),  # 1
        (54.054, 6.2, 1.691),
        (-4219.406, 0.186, None),
        (45.669, 4.8, 1.691),
        (185.307, d5, None),  # 5
        (87.438, 1.5, 1.7545),
        (15.312, 3.6, None),
        (-475.561, 1.5, 1.6968),
        (36.452, 0.5, None),
        (22.902, 3.5, 1.80518),  # 10
        (311.71, 1.3, None),
        (-34.414, 1.0, 1.72),
        (20.0, 3.0, 1.807),
        (88.423, d14, None),
        (94.309, 3.5, 1.58913),  # 15
        (-70.626, 0.15, None),
        (34.234, 3.0, 1.53241),
        (-100.0, 1.5, 1.80518),
        (143.605, d19, None),
        (26.274, 3.484, 1.60565),  # 20
        (113.387, 4.239, None),
        (-56.891, 4.521, 1.80518),
        (30.792, 1.822, None),
        (-194.584, 3.431, 1.56994),
        (-28.877, 0.2, None),  # 25
        (41.681, 4.67, 1.57616),
        (-117.383, d27, None),  # 27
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
