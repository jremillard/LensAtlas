"""Zoom lens, 11 elements, 39.2 to 111.3 mm, f/4 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9, d15, d21
    1: (2.0231, 1.7729, 6.8043, 14.6915, 9.530542),
    2: (8.9913, 3.6733, 4.9039, 7.7233, 24.717905),
    3: (15.4527, 6.2072, 2.37, 1.2619, 53.493078),
}


def rows(d4, d7, d9, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (42.3709, 1.647, 1.80518),  # 1
        (22.8367, 0.634, None),
        (22.7973, 3.928, 1.6228),
        (-238.8026, d4, None),
        (-37.2609, 1.267, 1.77279),  # 5
        (18.5908, 2.914, 1.7552),
        (-148.0219, d7, None),
        (-25.574, 1.267, 1.77279),
        (-51.6916, d9, None),
        (0.0, 1.9, None),  # 10
        (81.5528, 2.027, 1.62041),
        (-44.9562, 0.127, None),
        (48.7867, 3.421, 1.5186),
        (-12.7597, 1.52, 1.80518),
        (-22.6826, d15, None),  # 15
        (-60.8357, 2.787, 1.7552),
        (-22.3536, 1.394, None),
        (-35.5209, 1.52, 1.7481),
        (-188.9484, 4.688, None),
        (-14.9094, 1.52, 1.713),  # 20
        (-136.7193, d21, None),  # 21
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
