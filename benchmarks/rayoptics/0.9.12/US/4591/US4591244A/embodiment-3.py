"""Zoom lens, 17 elements, 9.7 to 121.01 mm, f/1.6 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.48  # no value depends on it

POSITIONS = {  # d6, d11, d14, d30
    1: (0.99038, 50.92201, 5.27426, 20.99942),
    2: (32.62359, 14.34962, 10.21343, 20.999276),
    3: (48.04898, 3.86358, 5.27409, 20.998139),
}


def rows(d6, d11, d14, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (164.4751, 2.4, 1.80518),  # 1
        (57.57483, 1.5, None),
        (59.81973, 12.5, 1.6228),
        (-269.28461, 0.2, None),
        (59.54058, 7.0, 1.713),  # 5
        (270.98471, d6, None),
        (56.62441, 1.0, 1.79668),
        (16.34713, 7.1, None),
        (-20.96462, 1.0, 1.6935),
        (18.03228, 4.2, 1.80518),  # 10
        (639.47905, d11, None),
        (-26.5497, 1.0, 1.79668),
        (54.33568, 3.3, 1.80518),
        (-166.16348, d14, None),
        (-105.37465, 6.0, 1.50137),  # 15
        (-24.83766, 0.2, None),
        (226.03534, 9.5, 1.49782),
        (-22.78339, 1.0, 1.75692),
        (-70.94479, 0.2, None),
        (107.58399, 4.5, 1.50137),  # 20
        (-107.58399, 0.2, None),
        (34.69279, 6.5, 1.50137),
        (340.16833, 26.74563, None),
        (124.33392, 1.0, 1.79631),
        (19.23885, 5.0, None),  # 25
        (20.78059, 6.5, 1.5168),
        (-33.91813, 0.2, None),
        (59.95957, 6.5, 1.50137),
        (-16.59106, 1.0, 1.79631),
        (-83.63835, d30, None),  # 30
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
