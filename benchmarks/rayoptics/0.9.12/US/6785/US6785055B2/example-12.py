"""Zoom lens, 16 elements, 32.509 to 44.005 mm, f/2.5 to 2.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d13, d18, d22, d36
    1: (4.4, 1.0, 25.8, 9.85, 19.7, 0.597),
    2: (5.802, 6.215, 19.182, 19.35, 10.2, 0.594),
    3: (8.265, 12.04, 10.896, 27.65, 1.9, 0.589),
}


def rows(d8, d11, d13, d18, d22, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (307.028, 2.6, 1.5168),  # 1
        (37.837, 7.0, None),
        (644.841, 5.8, 1.713),
        (-61.528, 0.218, None),
        (111.915, 2.0, 1.62041),  # 5
        (33.953, 12.5, None),
        (-24.243, 1.8, 1.5168),
        (-77.516, d8, None),
        (-56.566, 1.9, 1.71736),
        (142.293, 9.2, 1.7725),  # 10
        (-36.032, d11, None),
        (50.807, 7.5, 1.4931),
        (-126.893, d13, None),
        (-56.864, 1.5, 1.48749),
        (32.311, 2.0, None),  # 15
        (38.04, 3.5, 1.7552),
        (122.104, 0.65, None),
        (0.0, d18, None),
        (213.814, 1.6, 1.834),
        (84.16, 1.0, None),  # 20
        (63.286, 4.8, 1.4931),
        (-170.997, d22, None),
        (129.915, 7.0, 1.4931),
        (-44.651, 1.7, None),
        (-46.154, 2.0, 1.834),  # 25
        (67.991, 5.7, None),
        (-186.413, 3.5, 1.4931),
        (-65.463, 0.3, None),
        (140.187, 6.8, 1.4931),
        (-59.074, 0.2, None),  # 30
        (50.117, 6.5, 1.4931),
        (0.0, 26.104, None),
        (0.0, 25.0, 1.5168),
        (0.0, 5.0, None),
        (0.0, 3.0, 1.50847),  # 35
        (0.0, d36, None),  # 36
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
