"""Zoom lens, 14 elements, 50 to 297.264 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d15, d25
    1: (1.107, 104.031, 4.459, 39.46482),
    2: (41.977, 48.89, 18.729, 39.466369),
    3: (67.286, 2.247, 40.063, 39.464495),
}


def rows(d5, d10, d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (308.3, 2.0, 1.7495),  # 1
        (111.0, 12.0, 1.50032),
        (-388.141, 0.2, None),
        (106.7, 8.0, 1.52),
        (2072.54, d5, None),  # 5
        (2900.0, 2.0, 1.713),
        (46.959, 9.2, None),
        (-65.2, 2.0, 1.62041),
        (39.92, 7.1, 1.68893),
        (-511.393, d10, None),  # 10
        (415.9, 5.1, 1.52),
        (-83.802, 0.2, None),
        (68.5, 10.2, 1.52),
        (-48.65, 2.0, 1.80518),
        (-97.436, d15, None),  # 15
        (-132.0, 2.0, 1.6935),
        (84.224, 1.542, None),
        (35.2, 5.5, 1.53256),
        (401.093, 1.0, None),
        (941.6, 2.0, 1.74443),  # 20
        (135.5, 57.5, None),
        (-21.47, 2.5, 1.76684),
        (-35.094, 0.2, None),
        (70.0, 5.5, 1.51783),
        (-137.617, d25, None),  # 25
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
