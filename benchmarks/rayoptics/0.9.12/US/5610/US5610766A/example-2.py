"""Zoom lens, 16 elements, 29.484 to 103.726 mm, f/3.55 to 4.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d25, d31
    1: (1.0, 17.853, 14.724, 4.692, 37.03541),
    2: (12.076, 8.824, 6.053, 12.897, 47.229481),
    3: (25.957, 1.5, 1.0, 15.746, 59.560032),
}


def rows(d5, d14, d21, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (126.7596, 1.6, 1.84666),  # 1
        (59.9852, 5.8, 1.60311),
        (-347.2283, 0.15, None),
        (45.274, 3.9, 1.48749),
        (156.901, d5, None),  # 5
        (120.92, 1.4, 1.7725),
        (18.721, 4.0242, None),
        (3047.8572, 2.6461, 1.80518),
        (-37.0378, 1.3, 1.804),
        (228.3308, 1.95, None),  # 10
        (-33.7906, 1.2, 1.6968),
        (65.9533, 0.15, None),
        (43.6355, 1.8, 1.80518),
        (-501.3406, d14, None),
        (0.0, 0.8, None),  # 15
        (90.9139, 1.7377, 1.7725),
        (-85.1481, 0.15, None),
        (41.4589, 2.0872, 1.60311),
        (-4112.6141, 1.6096, None),
        (-35.8521, 1.2, 1.84666),  # 20
        (-150.4069, d21, None),
        (105.1716, 2.933, 1.6516),
        (-58.0262, 0.15, None),
        (26.8682, 4.1072, 1.84666),
        (22.0074, d25, None),  # 25
        (-210.2986, 2.6654, 1.48749),
        (-38.0554, 0.15, None),
        (254.169, 2.3166, 1.60311),
        (-104.053, 5.1336, None),
        (-23.325, 1.5, 1.84666),  # 30
        (-33.9547, d31, None),  # 31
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
