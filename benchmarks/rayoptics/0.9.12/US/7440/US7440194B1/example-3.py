"""Projection zoom lens, 12 elements in five groups. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d14, d21, d29
    1: (13.567, 15.678, 0.21, 0.2, 1.0),
    2: (7.962, 13.76, 3.281, 3.576, 1.0),
}


def rows(d6, d10, d14, d21, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (79.997, 4.758, 1.6879),  # 1
        (-4583.001, 0.353, None),
        (60.664, 1.8, 1.5382),
        (22.373, 8.82, None),
        (-67.588, 1.8, 1.6376),  # 5
        (31.666, d6, None),
        (-144.43, 7.0, 1.6885),
        (-46.511, 0.17, None),
        (40.133, 4.371, 1.7346),
        (-800.197, d10, None),  # 10
        (0.0, 0.17, None),
        (35.664, 3.542, 1.5362),
        (-24.865, 1.737, 1.5775),
        (-49.067, d14, None),
        (295.347, 1.931, 1.7544),  # 15
        (22.836, 5.871, None),
        (-13.832, 1.543, 1.7529),
        (57.817, 7.371, 1.5779),
        (-18.979, 0.17, None),
        (173.897, 5.237, 1.744),  # 20
        (-41.247, d21, None),
        (42.322, 5.064, 1.744),
        (-610.59, 4.028, None),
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
