"""Projection zoom lens with an image inside, 30 elements, 13.832 to 18.087 mm, f/2.444 to 2.573. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 48
EPD = 0.69  # no value depends on it

POSITIONS = {  # d35, d41, d47, d60
    1: (46.316, 28.94, 7.759, 6.212),
    2: (43.771, 18.091, 13.015, 14.351),
    3: (43.987, 2.0, 16.043, 27.197),
}


def rows(d35, d41, d47, d60):
    """Surfaces 1 to 68: radius (0 is flat), thickness, index."""
    return [
        (107.629, 7.4, 1.6968),  # 1
        (80.287, 15.542, None),
        (116.752, 6.1, 1.80518),
        (74.212, 13.796, None),
        (74.044, 17.7, 1.834),  # 5
        (230.596, 0.3, None),
        (45.596, 3.1, 1.80518),
        (25.707, 10.23, None),
        (41.726, 2.641, 1.90366),
        (20.04, 14.706, None),  # 10
        (-33.017, 2.2, 1.7725),
        (227.245, 9.87, None),
        (-148.578, 7.217, 1.8042),
        (-40.706, 25.248, None),
        (67.692, 5.586, 1.7552),  # 15
        (-99.528, 24.728, None),
        (-34.147, 2.0, 1.90366),
        (103.553, 2.576, None),
        (123.303, 10.351, 1.437),
        (-31.66, 0.3, None),  # 20
        (52.497, 11.574, 1.437),
        (-77.898, 0.86, None),
        (266.1, 2.273, 1.90366),
        (43.778, 1.969, None),
        (41.219, 13.469, 1.437),  # 25
        (-78.887, 0.3, None),
        (60.094, 8.235, 1.497),
        (-179.323, 5.956, None),
        (-42.514, 2.7, 1.60342),
        (53.664, 11.8, None),  # 30
        (108.515, 9.547, 1.80518),
        (-140.647, 41.738, None),
        (62.172, 6.599, 1.80809),
        (104.604, 7.213, None),
        (0.0, d35, None),  # 35
        (-117.357, 7.672, 1.90366),
        (-59.168, 26.093, None),
        (-43.827, 2.6, 1.65844),
        (-216.295, 5.981, None),
        (-46.895, 6.328, 1.6968),  # 40
        (-35.306, d41, None),
        (356.421, 5.009, 1.91082),
        (-97.422, 10.556, None),
        (-44.067, 1.9, 1.80518),
        (-84.634, 1.306, None),  # 45
        (-201.5, 4.841, 1.48749),
        (-43.528, d47, None),
        (0.0, 8.432, None),
        (-37.436, 1.3, 1.72916),
        (69.947, 14.023, None),  # 50
        (73.893, 9.276, 1.437),
        (-41.455, 2.38, None),
        (408.915, 6.325, 1.497),
        (-61.536, 6.955, None),
        (-38.383, 2.2, 1.6968),  # 55
        (103.893, 3.087, None),
        (242.956, 8.595, 1.497),
        (-59.397, 0.3, None),
        (285.594, 9.779, 1.497),
        (-58.392, d60, None),  # 60
        (109.102, 6.212, 1.497),
        (-1470.164, 15.3, None),
        (0.0, 85.0, 1.5168),
        (0.0, 5.0, None),
        (0.0, 3.0, 1.48749),  # 65
        (0.0, 0.0, None),
        (0.0, 1.0, None),
        (0.0, 0.5, None),  # 68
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
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
print(json.dumps(out))
