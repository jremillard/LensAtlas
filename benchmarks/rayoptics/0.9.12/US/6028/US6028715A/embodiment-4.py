"""Zoom lens, 16 elements, 97 to 41 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d15, d33
    1: (48.053, 5.0, 3.5, 10.202052),
    2: (24.111, 33.05, 9.392, 10.201966),
    3: (1.0, 65.188, 10.365, 10.201832),
}


def rows(d5, d11, d15, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (307.976, 4.5, 1.80518),  # 1
        (123.281, 8.8, 1.62041),
        (-859.247, 0.3, None),
        (106.105, 6.5, 1.62041),
        (505.623, d5, None),  # 5
        (174.902, 3.5, 1.497),
        (38.299, 15.5, None),
        (-148.257, 2.5, 1.497),
        (77.144, 0.3, None),
        (62.452, 5.0, 1.74),  # 10
        (156.006, d11, None),
        (-50.652, 1.5, 1.497),
        (40.554, 3.0, None),
        (45.905, 3.0, 1.7495),
        (103.038, d15, None),  # 15
        (121.291, 3.0, 1.6968),
        (-106.671, 0.3, None),
        (0.0, 0.3, None),
        (45.893, 5.2, 1.62041),
        (-62.585, 1.5, 1.70154),  # 20
        (108.002, 1.8, None),
        (274.767, 1.7, 1.5168),
        (37.738, 46.0, None),
        (252.709, 11.0, 1.497),
        (-39.366, 1.5, None),  # 25
        (-38.598, 2.8, 1.7495),
        (-95.968, 0.3, None),
        (770.879, 6.0, 1.497),
        (-80.76, 0.3, None),
        (115.076, 6.0, 1.497),  # 30
        (-273.497, 5.0, None),
        (0.0, 102.5, 1.5168),
        (0.0, d33, None),  # 33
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
