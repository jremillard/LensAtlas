"""Projection zoom lens, 12 elements in five groups. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d14, d21, d29
    1: (12.818, 14.576, 0.2, 0.18, 1.0),
    2: (7.1, 12.761, 3.205, 3.31, 1.0),
}


def rows(d6, d10, d14, d21, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (79.971, 5.035, 1.6451),  # 1
        (-998.751, 0.15, None),
        (67.492, 1.8, 1.5569),
        (23.691, 8.847, None),
        (-65.086, 1.8, 1.5994),  # 5
        (31.281, d6, None),
        (-161.501, 6.962, 1.744),
        (-51.457, 1.83, None),
        (40.839, 4.456, 1.7491),
        (-423.711, d10, None),  # 10
        (0.0, 0.15, None),
        (34.659, 3.664, 1.5354),
        (-25.822, 1.5, 1.5807),
        (-51.645, d14, None),
        (397.031, 1.818, 1.7141),  # 15
        (21.915, 5.837, None),
        (-13.929, 1.501, 1.754),
        (59.422, 7.391, 1.5856),
        (-19.005, 0.15, None),
        (244.496, 4.966, 1.744),  # 20
        (-41.299, d21, None),
        (40.697, 5.372, 1.744),
        (-416.332, 3.0, None),
        (0.0, 23.0, 1.5168),
        (0.0, 4.0, None),  # 25
        (0.0, 0.5, 1.523014),
        (0.0, 1.0, None),
        (0.0, 2.2, 1.5168),
        (0.0, d29, None),  # 29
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
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
