"""Zoom lens, 16 elements, 51.35 to 131.5 mm, f/3.5 to 3.51. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d14, d29
    1: (2.992, 27.69, 9.813, 40.0),
    2: (35.463, 2.814, 2.218, 40.0),
}


def rows(d5, d11, d14, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (94.491, 1.7, 1.80518),  # 1
        (48.975, 8.0, 1.67025),
        (210.967, 0.1, None),
        (75.858, 5.0, 1.67003),
        (711.073, d5, None),  # 5
        (-685.698, 1.25, 1.6968),
        (22.818, 5.0, None),
        (-167.967, 1.15, 1.78797),
        (87.063, 0.5, None),
        (35.974, 3.1, 1.80518),  # 10
        (178.497, d11, None),
        (-51.445, 1.2, 1.67003),
        (76.788, 2.95, 1.6727),
        (-171.013, d14, None),
        (182.17, 3.25, 1.713),  # 15
        (-62.274, 0.1, None),
        (53.4, 5.0, 1.56384),
        (-69.343, 1.1, 1.79631),
        (264.636, 0.1, None),
        (24.845, 5.6, 1.51823),  # 20
        (-892.532, 1.0, None),
        (-257.253, 2.0, 1.79504),
        (38.392, 10.15, None),
        (117.099, 3.0, 1.516),
        (-98.961, 20.85, None),  # 25
        (-18.176, 2.0, 1.67003),
        (-31.73, 0.1, None),
        (800.124, 4.55, 1.66755),
        (-66.515, d29, None),  # 29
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
