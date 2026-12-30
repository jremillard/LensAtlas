"""Zoom lens, 10 elements, 29 to 87.11 mm, f/3.5 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d18
    1: (34.07, 6.23, 7.92, 36.697608),
    2: (11.38, 9.15, 5.0, 52.929052),
    3: (1.35, 12.85, 1.31, 73.464016),
}


def rows(d6, d11, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (55.839, 1.2, 1.60311),  # 1
        (21.083, 9.05, None),
        (737.998, 1.5, 1.6779),
        (36.2, 0.74, None),
        (30.938, 3.26, 1.84666),  # 5
        (50.0, d6, None),
        (25.702, 4.17, 1.58913),
        (-55.555, 0.1, None),
        (30.938, 4.34, 1.51742),
        (-30.938, 1.0, 1.80518),  # 10
        (192.73, d11, None),
        (-50.204, 2.5, 1.80518),
        (-15.0, 1.0, 1.8061),
        (52.464, d14, None),
        (-196.68, 3.37, 1.7725),  # 15
        (-18.847, 0.93, None),
        (-14.155, 1.0, 1.80518),
        (-20.872, d18, None),  # 18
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
