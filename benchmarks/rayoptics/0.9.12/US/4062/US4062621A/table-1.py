"""Zoom lens, 16 elements, 7.22 to 43.86 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.36  # no value depends on it

POSITIONS = {  # d5, d10, d15, d28
    1: (1.491, 38.321, 1.7348, 11.277),
    2: (17.7851, 17.1018, 6.6573, 11.277),
    3: (27.1882, 2.7508, 11.6103, 11.277),
}


def rows(d5, d10, d15, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (166.0901, 1.702, 1.755),  # 1
        (45.72, 11.43, 1.623),
        (-233.4001, 0.1016, None),
        (50.3428, 7.112, 1.651),
        (301.7523, d5, None),  # 5
        (70.358, 0.8, 1.639),
        (16.8656, 6.584, None),
        (-24.003, 0.8, 1.62),
        (19.1008, 3.556, 1.785),
        (59.9948, d10, None),  # 10
        (53.975, 0.8, 1.805),
        (21.3106, 5.121, 1.64),
        (-31.623, 0.1016, None),
        (23.2664, 3.15, 1.691),
        (101.5237, d15, None),  # 15
        (-45.5168, 0.711, 1.691),
        (12.8016, 2.2758, None),
        (14.6431, 2.091, 1.805),
        (27.432, 14.224, None),
        (17.272, 3.226, 1.744),  # 20
        (-30.4292, 1.6764, None),
        (-19.304, 0.711, 1.805),
        (17.1196, 0.889, None),
        (173.1519, 4.496, 1.805),
        (16.51, 2.794, 1.744),  # 25
        (-21.8034, 0.127, None),
        (14.9758, 3.023, 1.734),
        (424.1817, d28, None),  # 28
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
