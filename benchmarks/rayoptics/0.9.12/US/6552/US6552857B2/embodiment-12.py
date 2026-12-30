"""Lens with several focus positions, 9 elements, 85 to 84.51 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d16, d18
    1: (8.39, 2.13, 38.988228),
    2: (1.39, 3.21, 44.919136),
}


def rows(d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (51.703, 4.74, 1.6968),  # 1
        (129.933, 0.07, None),
        (38.602, 4.24, 1.6968),
        (66.211, 2.75, None),
        (79.762, 1.4, 1.6668),  # 5
        (29.374, 12.38, None),
        (23.999, 4.1, 1.56873),
        (144.343, 2.31, None),
        (-112.419, 1.2, 1.60562),
        (25.214, 7.4, None),  # 10
        (137.993, 1.2, 1.80518),
        (41.27, 0.37, None),
        (39.718, 5.7, 1.834),
        (-63.323, d14, None),
        (-51.043, 3.84, 1.8061),  # 15
        (-26.454, d16, None),
        (-23.169, 1.19, 1.60717),
        (-99.497, d18, None),  # 18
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
