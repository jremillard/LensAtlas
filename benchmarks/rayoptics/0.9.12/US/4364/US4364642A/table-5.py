"""Zoom lens, 20 elements, 7.09999 to 16.79752 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20  # not given in the patent
EPD = 0.35  # no value depends on it

POSITIONS = {  # d6, d11, d16, d35
    1: (0.4552, 68.35847, 1.97315, 9.3),
    2: (15.4552, 45.244, 10.0877, 9.3),
}


def rows(d6, d11, d16, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (176.92087, 1.7, 1.80518),  # 1
        (58.38933, 0.36558, None),
        (62.19996, 8.5, 1.64),
        (-191.8179, 0.2, None),
        (39.6574, 6.5, 1.64),  # 5
        (143.01739, d6, None),
        (129.78502, 1.0, 1.713),
        (16.80761, 5.3, None),
        (-34.01836, 1.1, 1.6968),
        (18.9559, 4.65, 1.80518),  # 10
        (92.16712, d11, None),
        (-838.2752, 1.19, 1.80518),
        (52.24124, 6.98, 1.64),
        (-38.78419, 0.2, None),
        (38.18037, 3.71, 1.6516),  # 15
        (307.1052, d16, None),
        (-57.6057, 0.8, 1.65844),
        (19.4725, 2.5, 1.7847),
        (52.49, 2.35, None),
        (0.0, 11.0, 1.63854),  # 20
        (0.0, 6.29, None),
        (23.66123, 3.24, 1.762),
        (68.22152, 2.73, None),
        (11.87949, 3.07, 1.713),
        (19.40767, 1.87, 1.80518),  # 25
        (8.62434, 6.0, None),
        (-14.71268, 1.0, 1.80518),
        (48.53416, 3.73, 1.691),
        (-20.15659, 0.56, None),
        (95.96153, 2.06, 1.6668),  # 30
        (-36.77944, 0.1, None),
        (19.73249, 1.98, 1.58267),
        (-413.07403, 1.2, None),
        (0.0, 6.8, 1.63854),
        (0.0, d35, None),  # 35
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
