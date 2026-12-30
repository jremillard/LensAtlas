"""Zoom lens, 14 elements, 8.6 to 50.4 mm, f/1.23 to 1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.43  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (1.0, 22.78, 4.574, 8.316855),
    2: (14.734, 6.139, 7.48, 8.317081),
    3: (23.654, 3.2, 1.5, 8.316813),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (71.522, 1.6, 1.80518),  # 1
        (33.291, 7.8, 1.5168),
        (-225.05, 0.1, None),
        (35.574, 5.25, 1.691),
        (331.979, d5, None),  # 5
        (1065.109, 0.8, 1.7725),
        (13.142, 3.5, None),
        (-17.737, 0.8, 1.717),
        (13.217, 3.8, 1.80518),
        (-64.206, d10, None),  # 10
        (-29.135, 0.9, 1.66998),
        (-425.067, d12, None),
        (106.558, 3.4, 1.72),
        (-26.686, 2.5, None),
        (0.0, 4.5, None),  # 15
        (22.581, 3.7, 1.691),
        (-973.434, 2.8, None),
        (-19.172, 1.3, 1.80518),
        (-105.306, 7.6, None),
        (47.566, 4.3, 1.729),  # 20
        (-31.532, 0.1, None),
        (23.741, 1.0, 1.76182),
        (11.655, 2.2, None),
        (17.917, 3.4, 1.691),
        (-130.248, 5.0, None),  # 25
        (0.0, 4.0, 1.5168),
        (0.0, d27, None),  # 27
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
