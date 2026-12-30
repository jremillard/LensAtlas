"""Zoom photo system for a microscope, 45 to 360 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d25
    1: (96.002, 3.887, 33.215),
    2: (53.833, 5.78, 73.491),
    3: (9.584, 64.922, 58.598),
}


def rows(d8, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (0.0, 121.0, None),  # 1
        (79.1185, 4.36, 1.48749),
        (-129.1452, 0.34, None),
        (134.8925, 4.2, 1.497),
        (-64.5941, 3.2, 1.834),  # 5
        (-1018.704, 47.545, None),
        (233.2438, 4.1, 1.48749),
        (-73.1117, d8, None),
        (0.0, 1.0, None),
        (2190.8495, 2.17, 1.755),  # 10
        (15.5321, 1.5, 1.7847),
        (30.5669, d12, None),
        (23.3958, 3.1, 1.76182),
        (12.1402, 2.7, 1.497),
        (-44.9651, 2.1639, None),  # 15
        (15.6099, 2.3703, 1.6779),
        (-90.4022, 9.4325, None),
        (202.7558, 1.2, 1.755),
        (18.2864, 1.3265, None),
        (-6.5567, 2.2446, 1.8061),  # 20
        (18.3072, 4.762, 1.6516),
        (-10.9, 0.1, None),
        (-20900.0, 2.0811, 1.755),
        (-20.0, 2.0, None),
        (0.0, d25, None),  # 25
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
