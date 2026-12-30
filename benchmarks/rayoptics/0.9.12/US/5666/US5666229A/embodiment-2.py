"""Zoom lens, 10 elements, 38.588 to 110.034 mm, f/4.2 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10, d14, d20
    1: (2.1268, 3.8183, 2.4853, 14.9351, 9.965875),
    2: (9.2518, 3.0683, 3.2353, 7.8101, 25.257),
    3: (15.2518, 1.3183, 4.9853, 1.8101, 51.92677),
}


def rows(d4, d8, d10, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (27.4519, 1.5, 1.80518),  # 1
        (18.3645, 0.625, None),
        (17.8638, 4.125, 1.5168),
        (-353.3817, d4, None),
        (-24.7098, 1.25, 1.79668),  # 5
        (12.8098, 0.625, None),
        (13.8214, 2.375, 1.80518),
        (80.4735, d8, None),
        (-156.8709, 1.875, 1.72),
        (-29.8857, d10, None),  # 10
        (0.0, 1.875, None),
        (40.3162, 3.875, 1.5186),
        (-9.4139, 1.5, 1.80518),
        (-15.6702, d14, None),
        (-185.0224, 3.125, 1.80518),  # 15
        (-25.8914, 0.625, None),
        (-41.5681, 1.375, 1.84042),
        (383.4941, 4.375, None),
        (-15.7164, 1.5, 1.77279),
        (-154.3462, d20, None),  # 20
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
