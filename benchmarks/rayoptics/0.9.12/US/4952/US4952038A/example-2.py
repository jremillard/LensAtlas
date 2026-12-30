"""Zoom lens, 9 elements, 39 to 63 mm, f/4.1 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16, d18
    1: (2.5, 15.773, 7.997363),
    2: (11.124, 6.279, 24.046266),
}


def rows(d4, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (21.871, 1.7, 1.80518),  # 1
        (15.128, 0.0, None),
        (15.128, 7.153, 1.7725),
        (37.106, d4, None),
        (-30.522, 1.0, 1.834),  # 5
        (13.594, 0.0, None),
        (13.594, 1.899, 1.80518),
        (26.194, 0.1, None),
        (22.915, 1.84, 1.6968),
        (-93.592, 3.45, None),  # 10
        (57.698, 1.615, 1.6968),
        (-24.119, 1.269, None),
        (-11.799, 1.0, 1.80518),
        (-22.851, 0.299, None),
        (-51.164, 1.703, 1.71736),  # 15
        (-15.252, d16, None),
        (-16.633, 1.7, 1.6968),
        (-78.091, d18, None),  # 18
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
print(json.dumps(out))
