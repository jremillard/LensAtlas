"""Zoom lens, 11 elements, 39 to 111.6 mm, f/4.1 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d9, d15, d21
    1: (2.0201, 1.7702, 6.7939, 14.669, 9.42728),
    2: (8.9776, 4.6164, 3.9477, 7.7115, 25.526735),
    3: (15.3026, 6.1977, 2.3664, 1.26, 54.110795),
}


def rows(d4, d6, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (37.8196, 1.645, 1.80518),  # 1
        (24.5032, 0.633, None),
        (24.8156, 3.922, 1.6228),
        (526.2988, d4, None),
        (-182.2654, 1.265, 1.67025),  # 5
        (262.9587, d6, None),
        (-25.9559, 1.265, 1.77279),
        (20.6272, 2.91, 1.7552),
        (-156.255, d9, None),
        (0.0, 1.898, None),  # 10
        (59.3285, 2.024, 1.62041),
        (-74.4488, 0.127, None),
        (42.7619, 3.289, 1.5186),
        (-11.731, 1.518, 1.80518),
        (-20.1969, d15, None),  # 15
        (-41.2914, 2.783, 1.7552),
        (-20.5561, 1.392, None),
        (-34.4616, 1.518, 1.7481),
        (-123.6789, 4.87, None),
        (-13.821, 1.518, 1.713),  # 20
        (-57.1001, d21, None),  # 21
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
