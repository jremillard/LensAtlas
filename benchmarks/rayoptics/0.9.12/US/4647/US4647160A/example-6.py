"""Wide-angle zoom lens, 9 elements, 100 to 189 mm, f/4 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d18
    1: (71.8061, 4.1667, 106.4044),
    2: (24.8926, 31.0787, 106.4075),
    3: (5.6103, 51.9624, 106.4118),
}


def rows(d6, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (84.825, 4.17, 1.6968),  # 1
        (42.356, 14.77, None),
        (-269.874, 3.33, 1.6968),
        (253.751, 1.2, None),
        (64.681, 5.18, 1.64769),  # 5
        (146.374, d6, None),
        (82.793, 8.55, 1.65844),
        (-254.758, 0.42, None),
        (51.671, 8.7, 1.66892),
        (228.819, 5.8, None),  # 10
        (-292.325, 10.01, 1.84666),
        (43.462, 12.27, None),
        (364.553, 7.56, 1.63636),
        (-74.877, d14, None),
        (-658.084, 2.78, 1.60311),  # 15
        (98.754, 1.04, None),
        (113.422, 8.33, 1.57099),
        (-4278.609, d18, None),  # 18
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
