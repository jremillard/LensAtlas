"""Zoom lens, 12 elements, 1 to 12.65 mm, f/1.65 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d15, d25
    1: (0.21, 5.96, 2.91, 0.353609),
    2: (3.61, 2.56, 2.28, 0.985058),
    3: (5.88, 0.29, 2.91, 0.352389),
}


def rows(d5, d11, d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (15.833, 0.346, 1.80518),  # 1
        (6.746, 1.5, 1.60311),
        (-38.377, 0.038, None),
        (6.039, 0.73, 1.6968),
        (15.975, d5, None),  # 5
        (7.024, 0.173, 1.883),
        (1.692, 0.786, None),
        (-3.073, 0.153, 1.6968),
        (2.791, 0.192, None),
        (3.248, 0.423, 1.84666),  # 10
        (-36.211, d11, None),
        (0.0, 0.288, None),
        (7.387, 0.807, 1.62588),
        (-2.053, 0.173, 1.7725),
        (-13.939, d15, None),  # 15
        (84.254, 0.48, 1.51633),
        (-4.349, 0.028, None),
        (8.629, 0.192, 1.80518),
        (2.482, 0.769, 1.48749),
        (-22.864, 0.028, None),  # 20
        (2.808, 0.538, 1.48749),
        (47.595, 0.769, None),
        (0.0, 0.48, 1.51633),
        (0.0, 3.461, 1.60342),
        (0.0, d25, None),  # 25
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
