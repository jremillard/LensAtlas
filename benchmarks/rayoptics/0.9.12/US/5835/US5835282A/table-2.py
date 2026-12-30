"""Zoom lens, 16 elements, 76.5 to 147 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d22, d25, d28
    1: (3.0, 44.8, 13.54, 10.18, 42.08126),
    2: (20.68, 26.42, 12.55, 11.17, 42.63696),
    3: (37.79, 1.5, 3.38, 20.34, 50.52209),
}


def rows(d8, d13, d22, d25, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (116.41, 7.69, 1.65159),  # 1
        (-1970.8, 0.1, None),
        (86.56, 7.43, 1.49782),
        (463.18, 6.5, None),
        (596.31, 3.5, 1.79504),  # 5
        (100.65, 1.0, None),
        (118.11, 5.0, 1.49782),
        (154.94, d8, None),
        (397.38, 3.77, 1.86074),
        (-131.48, 2.0, 1.64),  # 10
        (79.27, 6.19, None),
        (-71.22, 2.0, 1.6968),
        (213.21, d13, None),
        (0.0, 1.8, None),
        (-193.53, 2.0, 1.79504),  # 15
        (115.26, 6.06, 1.74809),
        (-74.31, 0.1, None),
        (172.68, 3.5, 1.8041),
        (-228.79, 0.1, None),
        (42.8, 8.77, 1.67024),  # 20
        (-201.62, 2.99, 1.79504),
        (76.04, d22, None),
        (-159.38, 4.95, 1.68893),
        (-41.45, 2.23, 1.603),
        (41.63, d25, None),  # 25
        (121.12, 6.81, 1.8041),
        (-41.87, 2.0, 1.80518),
        (-96.55, d28, None),  # 28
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
