"""Zoom lens, 16 elements, 81.995 to 195.995 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d18, d28
    1: (3.1983, 24.554, 18.5793, 59.473863),
    2: (28.3818, 14.8062, 3.1436, 59.474457),
    3: (40.507, 3.5877, 2.2369, 59.475233),
}


def rows(d5, d13, d18, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (102.933, 3.0, 1.80518),  # 1
        (72.817, 10.3, 1.49782),
        (-1208.506, 0.2, None),
        (107.315, 7.2, 1.49782),
        (1107.838, d5, None),  # 5
        (-427.809, 3.9, 1.62588),
        (-82.554, 1.6, 1.62041),
        (63.036, 16.6627, None),
        (-120.975, 1.5, 1.5168),
        (38.555, 4.5, 1.80458),  # 10
        (129.984, 3.5, None),
        (-94.774, 1.6, 1.713),
        (122.725, d13, None),
        (-496.023, 4.5, 1.51835),
        (-57.366, 0.2, None),  # 15
        (78.171, 8.5, 1.56384),
        (-50.04, 1.7, 1.75692),
        (-1381.323, d18, None),
        (42.137, 6.0, 1.49782),
        (155.005, 0.22, None),  # 20
        (32.919, 6.0, 1.53996),
        (41.016, 1.0, None),
        (39.546, 3.27, 1.80458),
        (27.62, 21.95, None),
        (115.322, 6.0, 1.60717),  # 25
        (-46.951, 2.63, None),
        (-33.211, 3.27, 1.744),
        (-139.379, d28, None),  # 28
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
