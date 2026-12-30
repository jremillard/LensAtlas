"""Telephoto lens, 22 elements, 779.97 mm, f/6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (255.258, 9.091, 1.53775),  # 1
    (1685.759, 0.5, None),
    (138.346, 12.666, 1.433837),
    (418.938, 72.302, None),
    (177.08, 3.0, 1.883),  # 5
    (76.888, 13.971, 1.437001),
    (2084.544, 1.0, None),
    (95.651, 14.302, 1.437001),
    (-201.556, 2.8, 1.48749),
    (121.665, 9.654, None),  # 10
    (151.928, 5.707, 1.66382),
    (1406.765, 2.1, 1.90265),
    (183.823, 51.181, None),
    (-1678.708, 1.3, 1.48749),
    (76.764, 30.161, None),  # 15
    (0.0, 19.548, None),
    (-279.837, 3.0, 1.48749),
    (-80.022, 1.5, None),
    (412.066, 3.5, 1.61266),
    (-55.502, 1.2, 1.59319),  # 20
    (63.474, 2.7, None),
    (-284.371, 1.2, 1.59349),
    (84.284, 2.0, None),
    (38.563, 7.2, 1.58144),
    (-69.15, 1.4, 1.59319),  # 25
    (285.565, 2.553, None),
    (348.792, 1.4, 1.92286),
    (31.874, 6.5, 1.62004),
    (-610.498, 9.22, None),
    (59.656, 9.0, 1.62004),  # 30
    (-34.04, 1.4, 1.59319),
    (549.515, 4.295, None),
    (-54.352, 1.4, 1.883),
    (60.916, 9.5, 1.737999),
    (-29.296, 1.4, 1.883),  # 35
    (-73.592, 79.80152, None),  # 36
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
