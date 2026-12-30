"""Zoom lens, 14 elements, 1 to 5.56 mm, f/1.6 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.091, 1.5019, 0.2359, 1.143292),
    2: (1.5119, 0.2231, 0.0938, 1.142915),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (4.9342, 0.0945, 1.80518),  # 1
        (2.3937, 0.4961, 1.51633),
        (-10.2228, 0.0118, None),
        (2.1189, 0.3622, 1.60311),
        (11.8103, d5, None),  # 5
        (5.1504, 0.063, 1.6968),
        (0.9067, 0.2717, None),
        (-1.1671, 0.063, 1.6968),
        (1.1671, 0.2441, 1.84666),
        (11.5367, d10, None),  # 10
        (-2.2007, 0.063, 1.713),
        (-50.7152, d12, None),
        (9.2253, 0.3465, 1.6968),
        (-1.7144, 0.0787, None),
        (0.0, 0.1575, None),  # 15
        (2.7254, 0.2913, 1.65844),
        (-11.0099, 0.1417, None),
        (-1.8215, 0.0866, 1.84666),
        (-7.3111, 0.0118, None),
        (1.634, 0.252, 1.56384),  # 20
        (6.1695, 0.8189, None),
        (2.57, 0.063, 1.834),
        (1.2021, 0.1024, None),
        (1.8982, 0.2362, 1.51633),
        (-2.9332, 0.0118, None),  # 25
        (3.6846, 0.2283, 1.51742),
        (-15.6427, 0.315, None),
        (0.0, 0.4331, 1.51633),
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
