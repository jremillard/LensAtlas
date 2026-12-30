"""Zoom lens, 16 elements, 7.61 to 56.98 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.38  # no value depends on it

POSITIONS = {  # d5, d10, d15, d29
    1: (4.2875, 38.4048, 1.6002, 11.42482),
    2: (22.3952, 14.257, 7.6403, 11.42731),
    3: (29.5554, 2.5857, 12.1514, 11.40586),
}


def rows(d5, d10, d15, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (240.7589, 1.651, 1.755),  # 1
        (51.1988, 12.7, 1.62),
        (-153.6954, 0.1016, None),
        (43.688, 7.7978, 1.651),
        (139.7, d5, None),  # 5
        (71.755, 0.8128, 1.639),
        (16.51, 6.6294, None),
        (-24.003, 0.8382, 1.62),
        (19.1008, 3.5052, 1.785),
        (59.9948, d10, None),  # 10
        (58.928, 0.889, 1.805),
        (21.7424, 5.6388, 1.641),
        (-30.226, 0.1016, None),
        (22.7203, 3.1496, 1.691),
        (93.1672, d15, None),  # 15
        (-45.5168, 0.7112, 1.691),
        (12.8016, 2.2352, None),
        (14.6431, 2.0574, 1.805),
        (27.0256, 11.049, None),
        (0.0, 3.556, None),  # 20
        (18.0848, 3.6576, 1.744),
        (-32.8168, 1.6002, None),
        (-21.9202, 0.7112, 1.805),
        (16.8656, 0.7366, None),
        (61.214, 4.318, 1.805),  # 25
        (14.5288, 3.2512, 1.744),
        (-26.9494, 0.127, None),
        (14.732, 2.5654, 1.734),
        (463.9259, d29, None),  # 29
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
