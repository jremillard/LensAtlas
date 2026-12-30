"""Zoom lens, 23 elements, 11 to 440 mm, f/2.1 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.55  # no value depends on it

POSITIONS = {  # d10, d16, d18, d21
    1: (0.7, 0.5, 135.73, 10.01),
    2: (94.66, 6.33, 24.21, 21.74),
    3: (124.33, 9.6, 11.22, 1.79),
}


def rows(d10, d16, d18, d21):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (409.19748, 3.0, 1.78),  # 1
        (146.05686, 1.073, None),
        (146.62324, 13.58698, 1.43875),
        (-2000.89272, 11.15, None),
        (176.90502, 7.31101, 1.496999),  # 5
        (642.09606, 0.2, None),
        (164.00945, 8.14483, 1.496999),
        (760.50287, 0.2, None),
        (150.15352, 6.60666, 1.496999),
        (362.62493, d10, None),  # 10
        (212.43495, 1.0, 2.0033),
        (23.63162, 7.54348, None),
        (-38.61056, 0.9, 1.816),
        (254.37113, 0.7, None),
        (66.58599, 4.66748, 1.92286),  # 15
        (-63.93812, d16, None),
        (-84.82044, 1.1, 1.816),
        (-637.40158, d18, None),
        (-46.25608, 1.3, 1.717004),
        (60.42386, 3.40831, 1.84649),  # 20
        (525.86703, d21, None),
        (0.0, 3.96745, None),
        (226.67058, 6.75742, 1.607379),
        (-52.36155, 0.15, None),
        (3180.72058, 3.29188, 1.518229),  # 25
        (-125.09849, 0.35, None),
        (39.06865, 9.43204, 1.48749),
        (-98.06367, 1.5, 1.834),
        (-2415.03003, 0.15, None),
        (36.73108, 8.3091, 1.48749),  # 30
        (-86.27365, 1.5, 1.882997),
        (30.30129, 50.0, None),
        (-120.62916, 4.64093, 1.517417),
        (-35.36457, 2.54355, None),
        (63.07563, 1.2, 1.785896),  # 35
        (31.79036, 6.49533, 1.517417),
        (-109.65039, 2.01, None),
        (76.16107, 5.44373, 1.517417),
        (-36.25647, 1.2, 1.834807),
        (48.07162, 0.66799, None),  # 40
        (33.72522, 4.04093, 1.48749),
        (1827.86184, 3.8, None),
        (0.0, 34.375, 1.60859),
        (0.0, 13.75, 1.5168),
        (0.0, 9.06, None),  # 45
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
