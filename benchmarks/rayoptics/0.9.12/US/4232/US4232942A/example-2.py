"""Zoom lens, 12 elements, 72 to 145.1 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d13, d21
    1: (3.383, 29.114, 5.4, 82.803868),
    2: (18.938, 13.559, 20.955, 82.764676),
    3: (29.968, 2.529, 31.985, 82.74359),
}


def rows(d3, d8, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (93.85, 2.5, 1.7552),  # 1
        (45.873, 9.1, 1.66672),
        (-841.936, d3, None),
        (-162.312, 1.35, 1.60311),
        (57.573, 2.44, None),  # 5
        (-62.644, 1.35, 1.60311),
        (51.763, 3.5, 1.7552),
        (-2739.5, d8, None),
        (1057.55, 3.47, 1.60311),
        (-56.3805, 0.15, None),  # 10
        (75.392, 4.39, 1.60311),
        (-57.0, 1.4, 1.7552),
        (-3578.3, d13, None),
        (-45.952, 1.2, 1.53996),
        (1540.6, 0.15, None),  # 15
        (37.454, 3.31, 1.66755),
        (-297.024, 5.74, None),
        (-109.144, 1.1, 1.6398),
        (33.671, 6.61, None),
        (239.68, 3.23, 1.6935),  # 20
        (-46.332, d21, None),  # 21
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
