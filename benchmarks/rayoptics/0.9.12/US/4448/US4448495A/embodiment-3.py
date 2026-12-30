"""Zoom lens, 14 elements, 51.35 to 131.5 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d11, d14, d25
    1: (1e10, 3.496, 27.945, 9.661, 40.003),
    2: (1e10, 35.967, 3.069, 2.065, 40.003),
    3: (420.865, 7.276, 31.396, 11.51, 40.003),
}


def rows(d5, d11, d14, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (109.108, 1.7, 1.80518),  # 1
        (52.045, 7.7, 1.6779),
        (271.045, 0.1, None),
        (73.746, 5.0, 1.66672),
        (669.887, d5, None),  # 5
        (-596.84, 1.25, 1.6968),
        (23.177, 5.0, None),
        (-187.747, 1.15, 1.78797),
        (80.762, 0.5, None),
        (36.04, 3.1, 1.80518),  # 10
        (178.634, d11, None),
        (-48.836, 1.15, 1.67025),
        (88.471, 2.95, 1.67163),
        (-145.23, d14, None),
        (644.641, 3.25, 1.62041),  # 15
        (-54.649, 0.1, None),
        (39.937, 6.1, 1.51823),
        (-366.908, 0.1, None),
        (22.847, 5.6, 1.51823),
        (-274.443, 2.0, 1.79504),  # 20
        (27.085, 35.55, None),
        (-17.44, 2.0, 1.67003),
        (-23.786, 0.1, None),
        (119.773, 4.55, 1.6172),
        (-81.958, d25, None),  # 25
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
