"""Zoom lens for a 35 mm camera, 11 elements, 35.9 to 102.8 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d17, d21
    1: (0.87, 35.9, 3.49, 40.466),
    2: (13.24, 22.66, 7.87, 42.4525),
    3: (41.8, 0.78, 25.55, 40.3527),
}


def rows(d3, d9, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (126.272, 1.5, 1.80518),  # 1
        (63.291, 5.56, 1.816),
        (0.0, d3, None),
        (187.195, 1.2, 1.863),
        (20.714, 6.4, None),  # 5
        (-70.881, 1.4, 1.618),
        (173.471, 0.1, None),
        (36.076, 3.8, 1.7552),
        (4990.77, d9, None),
        (32.512, 3.74, 1.757),  # 10
        (635.16, 4.36, None),
        (21.826, 3.74, 1.6968),
        (58.608, 1.87, None),
        (-110.51, 3.74, 1.8466),
        (20.069, 2.49, None),  # 15
        (121.643, 3.12, 1.62588),
        (-29.877, d17, None),
        (47.529, 2.5, 1.6206),
        (488.77, 1.0, None),
        (-376.05, 1.5, 1.61762),  # 20
        (52.751, d21, None),  # 21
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
