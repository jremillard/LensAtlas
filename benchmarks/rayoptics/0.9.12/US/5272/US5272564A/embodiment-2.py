"""Zoom lens, 13 elements, 100 to 299.698 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d15, d23
    1: (2.669, 38.983, 20.567, 66.003185),
    2: (41.124, 19.71, 1.384, 66.007641),
    3: (53.943, 0.438, 7.838, 66.0056),
}


def rows(d7, d12, d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (100.7, 9.0, 1.49782),  # 1
        (4521.274, 14.08, None),
        (81.2, 3.0, 1.80454),
        (53.4, 11.7, 1.49782),
        (759.864, 2.69, None),  # 5
        (3000.0, 3.5, 1.79631),
        (287.802, d7, None),
        (-807.0, 2.5, 1.65844),
        (44.76, 12.0, None),
        (-54.3, 2.5, 1.6968),  # 10
        (62.0, 3.5, 1.86074),
        (-712.817, d12, None),
        (137.0, 5.8, 1.5186),
        (-35.1, 2.8, 1.80384),
        (-60.378, d15, None),  # 15
        (53.7, 5.0, 1.49782),
        (-281.245, 8.0, None),
        (-872.0, 3.0, 1.7552),
        (236.527, 41.0, None),
        (122.5, 4.0, 1.53172),  # 20
        (-250.0, 4.3, None),
        (-37.7, 3.0, 1.51454),
        (-92.967, d23, None),  # 23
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
