"""Zoom lens, 12 elements, 82 to 196 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d12, d17, d21
    1: (1.8446, 14.4711, 25.4004, 23.3187, 40.317169),
    2: (22.7861, 15.4045, 13.1401, 13.7042, 61.258191),
    3: (40.5469, 18.2995, 2.9565, 3.2318, 79.019556),
}


def rows(d5, d9, d12, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (94.429, 2.0, 1.80518),  # 1
        (59.382, 4.0, 1.5168),
        (0.0, 0.2, None),
        (93.865, 3.4, 1.5168),
        (628.285, d5, None),  # 5
        (421.322, 1.5, 1.7481),
        (48.901, 1.0, None),
        (46.635, 2.5, 1.79504),
        (77.187, d9, None),
        (-35.631, 1.5, 1.79631),  # 10
        (233.897, 2.0, 1.80458),
        (-73.806, d12, None),
        (-635.118, 2.5, 1.62041),
        (-37.954, 0.2, None),
        (48.573, 4.5, 1.6228),  # 15
        (-30.436, 1.3, 1.79504),
        (-406.476, d17, None),
        (185.445, 2.7, 1.7847),
        (-65.898, 1.0, None),
        (-73.338, 1.5, 1.77279),  # 20
        (32.627, d21, None),  # 21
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
